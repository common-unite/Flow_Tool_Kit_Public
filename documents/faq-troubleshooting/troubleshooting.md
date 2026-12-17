# Troubleshooting

> Symptoms, causes, and solutions for common Flow Tool Kit issues.

{% hint style="info" %}
**Can't find your issue?** Check the [FAQ](../form-template-framework/faq/faq.md) for quick answers to common questions, ask in our [Slack community](https://common-unite.my.site.com/slack), or book a spot in our [daily office hours](https://calendly.com/common-unite/daily-office-hours).
{% endhint %}

## Form Builder Won't Load

**Symptom**: You click the Form Builder tab and see a blank screen, spinner that never stops, or an error message.

**Causes & Solutions**:

1. **Missing permission set**: Assign the **Form Builder Admin** or **Form Builder Manager** permission set to your user. Form Builder requires specific class and object access.
2. **Browser cache**: Hard refresh your browser (Cmd+Shift+R on Mac, Ctrl+Shift+R on Windows).
3. **Lightning Web Security**: If you're on an older org, check if Lightning Web Security is enabled. Go to **Setup → Session Settings** and look for "Use Lightning Web Security for Lightning web components."

## "No apex action available for FlowToolKit.Form\_Controller.getForm" After an Upgrade

**Symptom**: Right after a Flow Tool Kit package upgrade, every Flow Tool Kit form fails to load with the error `No apex action available for FlowToolKit.Form_Controller.getForm`. It is rare, and we have seen it once, in a sandbox, after an upgrade from 5.8.0.1.

**Cause**: When a managed package is upgraded, Salesforce marks every Apex class and trigger in the org as invalid ([Salesforce Help: Deployment error "Dependent class is invalid and needs recompilation"](https://help.salesforce.com/s/articleView?id=000388111&type=1)). Until the classes are compiled again, the form cannot call the Flow Tool Kit Apex class that loads it.

With **Compile on Deploy** on, Salesforce recompiles the org's Apex before a metadata deploy, package install or package upgrade completes. It is always on in production, and on by default in full sandboxes (an admin can turn it off there). It is off by default in developer, developer pro and partial copy sandboxes, in Developer Edition and trial orgs, and in scratch orgs, which is where this appears. The setting is **Perform Synchronous Compile on Deploy** under **Setup → Apex Settings**. See [Deploying Apex](https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-deploying.html) in the Apex Developer Guide.

**Solution**:

1. Go to **Setup → Custom Code → Apex Classes** (search Setup for "Apex Classes").
2. Click **Compile all classes** and wait for it to finish.
3. Reload the form. If it still fails, also open **Setup → Custom Code → Apex Triggers** and click **Compile all triggers**.

Compiling changes none of your forms or submissions.

**Prevent it in a sandbox**: before the next upgrade, go to **Setup → Apex Settings** and select **Perform Synchronous Compile on Deploy**, so the org compiles its Apex before the upgrade completes.

## Form Not Rendering on Flow Screen

**Symptom**: The Flow Form component appears blank or shows an error when you run/debug the flow.

**Causes & Solutions**:

1. **No form selected**: Verify the `formQualifiedApiName` property is set to a valid form name.
2. **Object mismatch**: The `object` property on Flow Form must match the object you selected when creating the form in Form Builder.
3. **Missing record variable**: Flow Form needs a record variable of the matching object type assigned to the `record` property.
4. **Permission set missing**: The running user (or debug user) must have the **Form Flow User** permission set at minimum.

## Fields Missing from the Form

**Symptom**: Some fields you added in Form Builder don't appear at runtime.

**Causes & Solutions**:

1. **Field-Level Security**: The running user may not have access to the field via their profile or permission set. Check **Setup → Profiles/Permission Sets → Field-Level Security** for the object.
2. **Conditional visibility**: The field may have a conditional visibility rule that's evaluating to "hidden". Check the field's conditional logic in Form Builder.
3. **Record type**: If the field is only on certain page layouts tied to specific record types, and the form's record has a different record type.

## Conditional Logic Not Working

**Symptom**: A field that should be shown/hidden based on another field's value is always visible or always hidden.

**Causes & Solutions**:

1. **Wrong field API name**: Conditional rules reference the API name. Double-check spelling and namespace prefix if applicable.
2. **Case sensitivity**: Picklist values in conditions are case-sensitive. "High" ≠ "high".
3. **AND vs OR**: If using multiple conditions with AND, all must be true. Switch to OR if you want any-one-true behavior.
4. **Controlling field not on form**: The field referenced in the condition must exist on the same form.
5. **Stale cache**: If you recently changed conditional logic, the form cache may be stale. See [Cache Reset](troubleshooting.md#form-cache-is-stale) below.

## Experience Cloud Form Is Slow

**Symptom**: Forms on Experience Cloud pages take 5-10+ seconds to load, or the browser freezes with large record sets.

**Causes & Solutions**:

{% hint style="danger" %}
**Check Lightning Web Security first.** This is the #1 cause of slow Experience Cloud forms. Lightning Locker Service (LWS disabled) wraps every object in heavyweight proxies; a form with 500+ records can freeze the browser for 8+ seconds. With LWS enabled, the same data renders instantly.
{% endhint %}

1. **Enable Lightning Web Security**: Go to **Setup → Session Settings** and enable "Use Lightning Web Security for Lightning web components." Test all components (especially Aura and third-party packages) for compatibility before enabling in production.
2. **Verify secure and persistent browser caching is on**: **Setup → Session Settings → Caching → "Enable secure and persistent browser caching to improve performance."** With it on, browsers keep Lightning component definitions and server responses across visits, so repeat page loads render the form with little or no server traffic. With it off, every visit re-downloads and re-fetches everything - the whole site feels several seconds slower on every load. It is on by default in production but can be switched off, and orgs created from scratch-org definitions frequently disable it deliberately (the definition key is `mobileSettings.enableS1EncryptedStoragePref2: false`), which also makes any performance testing on such orgs read far slower than what subscribers experience.
3. **Reduce record count**: If displaying large collections in Data Table, paginate or filter server-side.
4. **Check CSP Trusted Sites**: Missing Content Security Policy entries can cause resources to load slowly or fail silently.

## Form Cache Is Stale

**Symptom**: Changes you made in Form Builder aren't reflected at runtime. Old field order, removed fields still showing, or old conditional logic.

**Causes & Solutions**:

1. **Wait 5 minutes**: Form metadata is cached for performance. Changes may take a few minutes to propagate.
2. **Clear the cache manually**: open **Form Builder** and click **Reset Form Cache**. The button requires the **Form Component Admin** custom permission, and the reset runs as a background job - track it in Setup → **Apex Jobs**. See [Cache Reset](../advanced-topics/cache-reset.md).
3. **Hard refresh the browser**: Sometimes the browser caches old component JavaScript (Cmd+Shift+R / Ctrl+Shift+R).

{% hint style="warning" %}
Visiting `/apex/FlowToolKit__CacheFlow` does **not** reset the cache, despite what earlier versions of these docs said. That page is the internal render surface used by the flow warming job.
{% endhint %}

## Forms Are Correct but Slow on the First Load Each Day

**Symptom**: The form shows the right content, but the first person to open it each morning waits 20 seconds or more. Everyone after that gets it instantly, until the next morning.

This is not a cache staleness problem and resetting the form cache will not help. Salesforce recompiles each screen flow on its first run of the day, and after any metadata deploy in your org.

**Solution**: schedule the daily warmer so a background job pays that cost before your users arrive. See [Schedule Flow Cache Warming](../how-to-guides/schedule-flow-cache-warming.md).

## Every Form Load Is Slow, Not Only the First

**Symptom**: every form is slow to appear, every time, for every user. Reloading the same form does not make it faster.

**Cause**: the Flow Tool Kit cache partition has no capacity, so every form is built from scratch on every load. Measured on one form: **2,875 ms with no cache against 60 ms with it**. Nothing reports an error; it only looks slow.

**Check**: Setup → **Platform Cache** → open **FormComponents** (namespace FlowToolKit). The Organization cache should show at least 3 MB.

| What you see | What to do |
|---|---|
| 3 MB or more | The cache is not the problem. See [Experience Cloud Form Is Slow](#experience-cloud-form-is-slow) and [Forms Are Correct but Slow on the First Load Each Day](#forms-are-correct-but-slow-on-the-first-load-each-day). |
| 0 MB in a scratch org | The org definition is missing the cache features. Add them and create a new org; see [Where the Cache Lives](../advanced-topics/cache-reset.md#where-the-cache-lives). |
| No Platform Cache page | Professional Edition has no Platform Cache. Forms work, but every load builds cold. |
| 0 MB in any other org | Allocate capacity to FormComponents on the same page, then contact Common-Unite support: a certified install should never show 0 MB. |

## Deployment Fails for Form Metadata

**Symptom**: Change set or SFDX deployment fails with errors referencing Form\_\_mdt or related CMDT records.

**Causes & Solutions**:

1. **Missing dependencies**: Form Sections reference Forms, and Form Fields reference Sections. Deploy in dependency order, or include all related records.
2. **Missing package**: Flow Tool Kit must be installed in the target org before deploying form metadata. The CMDT types (`FlowToolKit__Form__mdt`) are part of the managed package.
3. **API name conflicts**: If the CMDT record already exists in the target org with the same qualified API name, the deployment may fail. Check for existing records.

## Permission Errors

**Symptom**: "Insufficient access" or "No access" errors when using Form Builder or filling out forms.

**Causes & Solutions**:

1. **Wrong permission set**: See the [Permission Sets](../getting-started/permission-sets.md) page to confirm the right assignment for the user's role.
2. **Object-level access**: The user needs at least Read access to the form's target object and its fields.
3. **Class access**: Invocable Actions and form rendering require Apex class access, which is included in the permission sets.

## Guest User Can't Access Forms on Experience Cloud

**Symptom**: Public (unauthenticated) users see errors or blank forms on an Experience Cloud site.

**Causes & Solutions**:

1. **Guest user profile**: The guest user profile must have Read access to the form's object and fields.
2. **Apex class access**: Grant the guest user profile access to the Flow Tool Kit Apex classes needed for rendering.
3. **Sharing rules**: Ensure sharing rules allow guest user access to the relevant records.
4. **CSP Trusted Sites**: Add necessary domains to Content Security Policy Trusted Sites in Setup.

See [Experience Cloud](../experience-cloud/experience-cloud-components.md) for full guest user setup guidance.

## Save Progress Fails or the Confirmation Page Never Appears

**Since 5.3 this no longer happens on the explicit save.** Save Progress, a page change that saves, and Submit all run the save flow, **(Form) Upsert | Overridable**, from Apex, and the packaged flow does not need the user to hold Update on Form Submission. A user whose only Flow Tool Kit permission set is **Form Flow User** can save the same submission again and again.

**If it still happens**, check these, in order:

1. **An override of the save flow set to User Context, Enforces User Permissions.** It runs with the user's own permissions, so the user needs Update on **Form Submission** and **Form Submission Stage**.
2. **A user who cannot run the save flow**, for example an override that their permission sets do not grant. The form falls back to a direct update, which needs Update.
3. **Record access.** Form Submission uses a **Private** external sharing model. The user must own the submission or have it shared with them. This matters when one person resumes a submission that someone else created.

**Related, signed-in users holding only Form Flow User:** autosave of a saved submission is skipped quietly (the next Save Progress or Submit saves everything), and **Email me a resume link** shows a message that they have no edit access. Both write the record directly.

**Solution when Update is needed**:

1. Create a permission set in your org granting **Edit** on `FlowToolKit__Form_Submission__c` and `FlowToolKit__Form_Submission_Stage__c`. Field-level access is already covered by Form Flow User.
2. Assign it **in addition to** Form Flow User to every user who fills out forms.
3. Do not assign it to the Guest User. Salesforce blocks that assignment and guests do not need it.

Form Flow User itself never grants Update: it must remain assignable to the Guest User, and Salesforce does not allow a guest user to hold the Edit object permission. See [Permission Sets](../getting-started/permission-sets.md) for the full explanation.

## Related Pages

* [FAQ](../form-template-framework/faq/faq.md): quick answers to common questions
* [Permission Sets](../getting-started/permission-sets.md): who gets what
* [Deployment Overview](https://github.com/common-unite/cUnite_FormBuilder/blob/master/documents/deployment/deployment-overview.md): deploying form metadata
