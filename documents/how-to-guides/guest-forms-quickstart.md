# Guest Forms Quickstart

> A checklist for putting a Form Template on an Experience Cloud site that anyone can fill out without logging in. Work through it top to bottom; each step links to the detailed page if you need more.

This video walks through letting guests in, the Form Template page, the guest permission set, the sharing rule and a test as a guest:

{% embed url="https://vimeo.com/1242821145" %}

{% hint style="info" %}
**Before you start:** Flow Tool Kit is installed, you have a Form Template that is **Active**, and Digital Experiences is turned on (**Setup → Digital Experiences → Settings → Enable Digital Experiences**).
{% endhint %}

## 1. Create the site

- [ ] **Setup → Digital Experiences → All Sites → New.**
- [ ] Pick a template. **Build Your Own (Aura)** needs the fewest extra settings. **Build Your Own (LWR)** works too; do the LWR extras in step 8.
- [ ] Give the site a name and a URL (for example `forms`), then **Create**.
- [ ] In the site's **Workspaces → Administration → Settings**, click **Activate**. A site that is not active shows guests nothing.

## 2. Let guests in

- [ ] Open the site in **Experience Builder** (**Workspaces → Builder**).
- [ ] **Settings → General → Public Access**: tick **Guest users can see and interact with the site without logging in**.
- [ ] Note the **Guest User Profile** link on the same panel. You use the guest user in steps 4 to 7.

## 3. Add record pages for Form Template and Form Submission

Object pages give every Form Template its own link on the site, so one page serves all your forms. Resume links from save and resume land on the Form Template page, and links to a saved submission open it on the Form Submission page. Flow Tool Kit ships a page template for each.

- [ ] In Experience Builder, open the **Pages** menu → **New Page** → **Object Pages** → choose **Form Template** → **Create**, then **Create** again. Builder adds a detail page, a list page and a related list page. The detail page is built from the **Form Template Detail** template Flow Tool Kit ships, so **Form (Template)** is already on it, bound to the page's record, with a page title from the record's name.
- [ ] Repeat for **Form Submission**. Its detail page holds the form too: given a Form Submission, it opens that submission with its saved answers.
- [ ] If a detail page shows standard record components instead of the form, open it → page properties (the gear) → **Page Variations** → **New Page Variation** → choose the **Form Template Detail** (or **Form Submission Detail**) template → **Next**, name it, **Create**, then make it the page's default variation and delete the standard one.
- [ ] **LWR sites:** the templates are for Aura sites. On an LWR site, remove the standard record components from each detail page and drag **Form (Template)** on instead, with **Record Id** set to `{!Route.recordId}`. Also drag **FlowToolKit LWR Support** into the site footer.
- [ ] **Publish** the site.

A form's link is then `https://<your site>/s/form-template/<Form Template Id>` (LWR sites have no `/s`). Share that link, use it in the resume email (see [Stages Mode](../form-template-framework/stages-mode.md)), and build buttons and menu items from it.

{% hint style="info" %}
**One fixed form instead:** on any regular page, drag **Form (Template)** and set **Record Id** to the Form Template's Id.
{% endhint %}

Guests read a Form Template page through the sharing rule in step 5. A Form Submission is private to external users, so the Form Submission page is for logged-in site members opening their own submissions; guests come back to a saved form through a resume link on the Form Template page instead.

## 4. Give the guest user the Form Flow User permission set

- [ ] In Experience Builder, **Settings → General → Guest User Profile** link → **View Users** → open the site's guest user.
- [ ] **Permission Set Assignments → Edit Assignments** → add **Form Flow User** (listed as **Form (Flow User)**) → **Save**.

Form Flow User gives guests Read and Create on the form objects and access to the packaged form flows. Guests can never hold Edit or Delete, which is why the save override in step 6 exists. See [Permission Sets](../getting-started/permission-sets.md).

- [ ] If the form writes to or reads other objects (Contact, Account, a custom object), grant the guest **Read** and **Create** on those objects and access to the fields the form uses, in a permission set of your own assigned the same way.

## 5. Share the records guests need

External users see no records by default. Create guest user sharing rules in **Setup → Sharing Settings**, in each object's **Sharing Rules** list, with **New** and the rule type **Guest user access, based on criteria**. Set each one to **Read Only**.

- [ ] **Form Template**: criteria **IsActive equals True**. Without it the form does not load for guests.
- [ ] **Form Component**, only if your form uses a [record Form Component](../form-configuration/form-components-system.md#site-guests-and-record-components): in a section, a Repeater or Table, or as the template's **Header** or **Footer** (a name ending in `_v0`, `_v1` and so on). Criteria **Active equals True**. Without it the section, Repeater, Table, Header or Footer shows a **Form Load Error** naming the component and saying to share the Form Component object. Keep each record component your forms use Active: the rule shares only active ones. Components built in the Form Builder as metadata (`Form__mdt`) need no rule. Form Components hold the form's design, never anyone's answers.
- [ ] **Form Submission**, only if your templates use a [Pre-fill Template](../form-template-framework/prefill-templates.md#who-can-read-the-pre-fill-template): criteria **Is Pre-fill Template equals True**. Key the rule on that checkbox, never on the record type. Without it the form opens without its default answers and shows a notice saying so.
- [ ] Any other records the form shows or searches, for example Accounts in a [Record Picker](use-the-record-picker.md). Share only what the form needs, with criteria. A guest sharing rule makes those records visible to anyone on the internet.

## 6. Set up the save override for guests

Guests save through the flow **(Form) Upsert | Overridable**. The packaged flow runs as the respondent, so a guest save is refused whenever it would update a saved submission (save and resume) or point at a record the guest cannot read (an Account or Contact passed in the URL or by a prefill flow). Since 4.46 the form shows the refusal instead of a false "Submitted successfully".

- [ ] **Setup → Flows** → open **(Form) Upsert | Overridable** → **Save As** to create your override.
- [ ] In the new flow, open the flow's properties (**Show Advanced**) and set **How to Run the Flow** to **System Context Without Sharing-Access All Data**. Save and **Activate**. From then on every form uses your override instead of the packaged flow.
- [ ] Grant the override to the guest user. Preferably create a permission set of your own, add the override under **Flow Access**, and assign it to the guest user as in step 4; the guest user's profile works too. Form Flow User only grants the packaged flow; without a grant for your override the save fails with "You do not have permission to run this form's save process".

{% hint style="warning" %}
**Your override runs without sharing for anyone who can open the form.** Keep it to saving the submission it receives, and review it like any other code that runs for the public. Flow Tool Kit ships nothing in system mode; the override is yours. See [Guest users and the upsert override](../form-template-framework/prefill-flow.md#guest-users-and-the-upsert-override) and, if the override is deployed with metadata rather than built in Setup, [Overriding Packaged Flows](../advanced-topics/overriding-packaged-flows.md): it may arrive inactive, and a flow with a local action needs API 63 or later.
{% endhint %}

If your templates use a **prefill flow** or **resume links**, their overrides need the same treatment; see [Prefill Flow](../form-template-framework/prefill-flow.md) and [Stages Mode](../form-template-framework/stages-mode.md).

## 7. Optional extras

- [ ] **Bot protection:** [Add reCAPTCHA](add-recaptcha.md). Guests also need the external credential access that page lists.
- [ ] **A live list on the page:** if guests should see a **Form (Dynamic Repeater)**, go to **Setup > UI API Access Controls** and turn off **Block GraphQL API for Guest Users** (it then reads **Allowed**). New orgs block it, and guests then see "Records could not be loaded." A card that names a record's owner shows guests that person's real name. See [Guests and a live Repeater](../experience-cloud/styling-design-blocks.md#show-the-pages-record-in-a-block).
- [ ] **Speed:** confirm **Setup → Session Settings → Use Lightning Web Security for Lightning web components** is on.
- [ ] **On your own website instead of the site page:** use [Iframe Embed](../advanced-topics/iframe-embed.md); steps 4 to 6 apply to that site's guest user too.

## 8. LWR sites only

- [ ] **Workspaces → Administration → Preferences**: turn on **Allow guest users to access public APIs**. Without it the form does not load for guests. It is not deployable, so set it in every org and after every sandbox refresh.
- [ ] Turn on **Let guest users view asset files, library files, and CMS content available to the site** if forms use image assets.
- [ ] **Publish the site again after every Flow Tool Kit upgrade.**

Details: [LWR Sites: Setup and Considerations](../experience-cloud/lwr-site-component-support.md).

## 9. Test as a guest

- [ ] Open `https://<your site>/s/form-template/<Form Template Id>` in a **private browser window**, where you are not logged in to Salesforce.
- [ ] The form loads, any default answers are filled in, and no warning toast about default answers appears.
- [ ] Fill it out and submit. You see the confirmation, and a new **Form Submission** appears in Salesforce with the related records your form creates.
- [ ] Save progress, then save again on the same submission. If the form uses resume, open the resume link in a new private window and submit. These are the saves the override exists for.
- [ ] Test the URL parameters and prefill your real links will carry, with real records.

## If something is wrong

| What the guest sees | Fix |
| --- | --- |
| "Page not found" or an empty record page | Step 3: the object page exists, its default variation holds Form (Template), and the site is published. |
| Nothing, or "You can't view this form" | Step 5: Form Template sharing rule, and the template is Active. Step 1: the site is active. |
| Blank or spinning form, or a form with no fields, on an LWR site | Step 3: FlowToolKit LWR Support placed in the site footer, not on one page only, and the site published. Step 8: public APIs on. |
| "You do not have permission to run this form's save process" | Step 6: the override is Activated and granted to the guest user (permission set Flow Access or profile). |
| "could not be updated with your current access", "linked to a record you do not have access to" or "do not have access to save" | Step 6: set the override to System Context Without Sharing, or fix the URL or prefill that passes a record the guest cannot read. |
| The save still fails after you activated the override or assigned the permission set | A guest session that started earlier keeps the access it had. Test in a new private window, or log out of the site at `https://<site domain>/<site path>/secur/logout.jsp` and load the form again. |
| "does not accept the value" | A URL or prefilled value is not one of the field's picklist values. Add the value or change what the link or prefill sends. |
| "...this form's pre-fill template is not shared with you" | Step 5: the Pre-fill Template sharing rule on Is Pre-fill Template. |
| "Form component ... could not be read", or the header, footer or a section is missing | Step 5: the Form Component sharing rule on Active equals True, and the component named in the message is Active. |
| Changes from an upgrade do not show on an LWR site | Step 8: publish the site. |
| The form is slow | Step 7: Lightning Web Security. |

## Related Pages

- [Deploy to Experience Cloud](deploy-to-experience-cloud.md): placing and configuring Flow Tool Kit components on any site
- [Experience Cloud Components](../experience-cloud/experience-cloud-components.md): every component available in Experience Builder
- [Permission Sets](../getting-started/permission-sets.md): what each Flow Tool Kit permission set grants
- [Prefill Templates](../form-template-framework/prefill-templates.md): default answers for new submissions
