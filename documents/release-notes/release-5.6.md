# Release 5.6

{% hint style="info" %}
**Install or upgrade:** get the latest release from the [Common-Unite install page](https://install.common-unite.com/products).

**Questions?** Ask in our [Slack community](https://common-unite.my.site.com/slack), or book a spot in our [daily office hours](https://calendly.com/common-unite/daily-office-hours).
{% endhint %}

## New features

### Choose a Repeater or Table section's Edit Form from a list

{% embed url="https://vimeo.com/1251102034" %}

Walkthrough: [Choose a section's Edit Form from a list](https://vimeo.com/1251102034).

A Repeater or Table page section's **Edit Form** decides the form its row window opens: **New**, **Edit** and **Clone** on a Table, **Edit** on a Repeater. You can now pick it in the Form Builder: open the section, click **Customize**, then **Actions**. **Edit Form** sits at the top of the panel. Before, the only way to set it was to open the section record and type the form's API name, and a typo opened the wrong form or showed an error.

- The list holds the regular forms on the section's own object, the object chosen in the section's **Component** settings. Table components are not offered, and Actions adds no object setting of its own.
- Clear the picker and **Save** to leave Edit Form blank: a Table then shows no New, Edit or Clone, and a Repeater no Edit.
- A saved Edit Form that no longer exists, or that you cannot read, stays in the picker marked **(not found)** instead of being cleared, so you can see it and change it.

Sections keep the Edit Form they have.

Learn more: [Pages and Sections: Choosing the Edit Form](../form-template-framework/pages-and-sections.md#choosing-the-edit-form).

## Bug fixes

### A resume link brings back every Repeater and Table row

{% embed url="https://vimeo.com/1251321277" %}

When someone saved a form with Save Progress and came back through the resume link, their answers returned but their Repeater and Table rows did not: the section showed one blank row, or none. Saving again from there could replace the saved rows with the blank one.

What changes:

- **Every saved row comes back.** The form rebuilds the rows from the saved draft as soon as the prefill flow returns it, before the page draws. This holds for a site guest and for a signed-in person, on Aura and LWR sites.
- **A signed-in person's rows come back too.** A signed-in save turns the rows into related records. Reopening the link now reads those records back, with that person's own access.
- **Saving again keeps the rows.** Save Progress after reopening the link keeps every row the draft held, with any edits made to them.
- **A prefill flow that returns the rows itself still works.** A row your flow returns in `prefillRelatedRecords` takes the place of the same saved row, so nothing shows twice.

A guest can open a resume link only where your org has its own prefill flow for it, as before. See [Guest User Considerations](../form-template-framework/save-progress-email.md#guest-user-considerations). Nothing here gives a guest access to more records.

Rows already erased by a save made before this fix are not recovered.

Learn more: [Save Progress Email](../form-template-framework/save-progress-email.md).

### Repeater and table rows belong to whoever owns the submission

When someone filled in a repeater or a table on a public or embedded form, the rows, and the Contacts and other records converted from them, were owned by Automated Process instead of the person who owns the Form Submission. In an org with private Contacts or Accounts, the owner of a submission could not see the people created from its own rows.

What changes: whoever owns a Form Submission now also owns all of its rows, however they were saved: by a site guest, through an embedded form, by a signed-in person, with or without a Form Template on the row, and whatever the template's **Default Owner**. Records converted from a row follow the row's owner, as before. A row moved under another submission takes that submission's owner.

When the submission is owned by an inactive user, a row keeps its own owner. The person saving a row must be able to read its submission for the row to follow it.

Rows saved before the upgrade keep their owner. When an existing submission's owner changes, its rows follow.

### An automation can change a submission's owner or parent

When an automation running as Automated Process changed the owner or the parent of a Form Submission, the save was refused. This could happen in an org's own flow or Apex that runs on a platform event. The package's own conversion makes neither change today, except on a guest's row that an older version left naming its submission by text.

What changes: the save goes through, and the submission's rows follow it to the new owner, as they already do when a signed-in person makes the change. No permission set is needed.

**A row has its submission's owner, a queue included, when the person saving can read the submission.** A child row cannot inherit access from its submission, so access follows the owner. A row now takes its submission's owner when it is created and whenever that owner changes, whoever saves it and whether or not it has a Form Template, when the person saving can read the submission. Before, a row with no Form Template, or with **Default Owner** set to User, stayed with the person who saved it when a queue owned the submission. Records converted from a row follow the row's owner.

**An inactive owner no longer stops a save.** When a form's template, its campaign or the submission a row belongs to is owned by an inactive user, the record is saved and keeps its own owner. Before, the save was refused wherever that owner would have been copied. The same holds when a submission that has an inactive owner is moved: its rows keep the owners they have. This needs the person saving to be able to see the inactive user. An anonymous submission is the exception: a signed-in person's new one, or a draft of theirs that becomes anonymous, is not saved when the owner its form names is inactive, and the form says why and what to do: the packaged **(Form) Global Form Submission | Utility | Upsert Form** flow now gives that message alone as its error, and any other error is unchanged. Give the template or campaign an active owner.

What else changes for records saved by Automated Process:

- **New submissions.** A new submission an org's own automation saves takes the owner its form's **Default Owner** names, the template's or the campaign's. Before, it stayed with Automated Process.
- **Resume links.** If an org's own automation requests a resume link as Automated Process, the request is now kept and the email goes out when the template allows it.

Rows saved before the upgrade keep their owner.

Learn more: [Anonymous Submissions: What the checkbox does](../form-template-framework/anonymous-submissions.md#what-the-checkbox-does).

### Surveys on record Form Components save their total and report their answers

{% embed url="https://vimeo.com/1251405306" %}

A survey section can use a Form Component saved as a record, the kind you create in the Form Components tab and the kind the Template Catalog installs. Two things that worked on a metadata Form Component did not work there:

- **The Likert Matrix total was not saved.** The total showed under the matrix, but the number field chosen as **Total Score Result Field** stayed blank, so a section, question or page shown by score never appeared.
- **Question Reporting got no answers, and the conversion could fail.** With **Enable Form Analytics** on, a submission wrote no Submission Answers. When nobody signed in was running it, which is how conversions run, the missing answers step also left the submission's Conversion Status at Error.

What changes:

- **The total is saved** on record Form Components, including designs saved before this release, so rules, reports and flows can use the score.
- **The Form Builder shows the saved choice.** Open a Likert Matrix section on a record Form Component and **Total Score Result Field** shows the field it saves to, where it used to show None. Copying the component keeps it.
- **Answers are written** for every question on a record Form Component, in order, following its show rules, and the Analytics tab charts them.

**If you made your own permission set** and it leaves out a field of the Form Component objects, the person is now refused on the Analytics page for record component surveys. The packaged Admin, Manager, Internal User and Flow User sets already include them.

Nothing needs to be saved again on your forms. Submissions that ended in Error for this reason keep that status until you reprocess them from the Form Template, which also writes their answers.

Learn more: [Likert Matrix Sections: Total score](../form-configuration/likert-matrix-sections.md#total-score) and [Question Reporting](../form-configuration/question-reporting.md).

### Table sections keep to their Min and Max

{% embed url="https://vimeo.com/1250929854" %}

Before and after, on video: [Table sections keep to their Min and Max](https://vimeo.com/1250929854).

A Table section now follows the **Min** and **Max** set on it, as the fields' help always said:

- **Max:** once the table holds that many rows, the **New** button is hidden and **Clone** leaves the row menu.
- **Min:** at that many rows, **Delete** leaves the row menu (bulk delete too, when deleting the selected rows would go below Min), and the page will not continue with fewer rows. The respondent sees "This table needs at least 2 row(s). Add a row to continue."
- **Blank** Min or Max means no limit.

Before, both values were ignored: a respondent could add rows past Max, delete below Min and continue with an empty table. Rows the respondent deleted do not count. The same applies to the Table component placed on a Flow screen with its Minimum and Maximum Number of Records set.

Min and Max default to 1 and 5, so Table sections saved before this release carry those values even if nobody chose them. Both are set in the Table section's Customize window in the Form Builder, where clearing them means no limit.

Learn more: [Use Data Tables: Min/Max Rows](../how-to-guides/use-data-tables.md#min-max-rows).

### Table and Repeater section settings match the preview

{% embed url="https://vimeo.com/1251092929" %}

Before and after, on video: [Table and Repeater section settings match the preview](https://vimeo.com/1251092929).

A Table or Repeater page section now behaves the same in the live form as in its record-page preview, so the form a respondent gets is the one you built.

- **Edit Form decides the row window.** A Table section opens **Edit Form** for **New**, **Edit** and **Clone**, in the live form and in the preview. Before, the preview opened **Alternate Form** while the live form opened Edit Form. **Alternate Form** is no longer read; its help now says so. The field once labelled `FormQualifiedApiName` is now labelled **Edit Form**.
- **Repeater Edit works.** With **Enable Edit Action** on and an **Edit Form** set, each repeater row offers Edit, which opens that form in a window. Before, the Edit button never appeared. New and Clone on a repeater still add a row in place with the section's own form.
- **Table display settings reach the live form.** **Display Row Numbers**, **Hide Column Headers**, **Hide Footer**, **Row Style** and **Prevent Column Resize** now apply to respondents too, not only in the preview. A Table page section always hides row action indicators, in the live form and the preview, so **Disable Row Action Indicators** no longer has an effect on page sections. Bulk edit on a Table section is not part of this change.
- **A blank Max means no maximum** on a Repeater section, in the live form and the preview. Before, a blank or 0 Max stopped at 10 rows in the live form and 5 in the preview. A new section still starts at 5. The section settings now refuse a Repeater Max of 0 or less with a plain message; a Repeater saved earlier with 0 or less is read as blank.

A Table section that set only **Alternate Form** shows no New, Edit or Clone, in the live form or the preview.

Learn more: [Pages and Sections: Repeater and Table Section Settings](../form-template-framework/pages-and-sections.md#repeater-and-table-section-settings).

### A Table section shows New, Edit and Clone only when its Edit Form is set

{% embed url="https://vimeo.com/1251379161" %}

Before and after, on video: [A Table shows New, Edit and Clone only when its Edit Form is set](https://vimeo.com/1251379161).

**New**, **Edit** and **Clone** on a Table page section open the section's **Edit Form** in a window. With no form to open, the window was empty, and saving it added blank rows to the submission. Now, when **Edit Form** (`Edit_FormQualifiedApiName__c`) is blank, the section shows its table with no New, Edit or Clone, in the live form and in the section's preview. Delete is not affected.

The table component's own **Default Record Edit Form** does not count. Tables on a flow screen, lookups and the Form Builder are unchanged.

An existing Table section with a blank Edit Form loses New, Edit and Clone until one is set. That includes a section over the packaged **Items Table**, whose own form is **Table Item**. The **Edit Form** is chosen in the section's **Customize** window, under **Actions**.

Learn more: [Pages and Sections: Repeater and Table Section Settings](../form-template-framework/pages-and-sections.md#repeater-and-table-section-settings).

### The Continue button follows page rules on the page you are on

{% embed url="https://vimeo.com/1250923322" %}

A page can carry a rule that shows it only for some answers, such as a Volunteer availability page that appears only when someone answers Yes to "Would you like to volunteer with us?". When that question sat on the page the person was on, the page list on the left picked up the new page straight away, but the button at the bottom did not change. Page 1 of what was now a two-page form still offered **Submit Form**, so nothing told the person that more of the form was coming. The same gap worked the other way: an answer that hid every later page could leave **Continue** on what had become the last page.

What changes:

- **The forward button follows the answer.** When an answer shows a later page, the button turns into Continue (or the page's own button label). When an answer hides every later page again, it turns back into Submit (or your Submit Button Label, or the review screen's button when a review screen follows).
- **The Back button follows it too.** When an answer shows or hides a page before the one the person is on, Back points at the page that now comes before it.
- **Answering never moves the page.** The buttons change in place: the form does not scroll to the top or re-enter the page.

Learn more: [Page Conditional Logic: How It Works](../form-template-framework/page-conditional-logic.md#how-it-works).

### Survey Section: a question with a show rule now follows its rule

{% embed url="https://vimeo.com/1251088160" %}

Inside a Survey Section, a question with a conditional rule could appear whatever the answer. It happened when the section used its own stored design (the Form Builder's custom mode, which every Template Catalog section uses): the follow-up showed before anything was answered, stayed after an answer that should hide it, and the survey counted it as a question ("Question 2 of 4").

Now the question shows and hides with its rule inside a Survey Section, exactly as it does outside one, and the survey's question count leaves out a hidden question. Sections that load their Form Component by name were not affected.

Non-survey sections on the same page still dim while a survey is in progress. That is how a Survey Section works and has not changed.

No setup is needed.

Learn more: [Survey Mode: Conditional questions](../form-template-framework/survey-mode.md#conditional-questions).

### Integer fields take numbers above 9

{% embed url="https://vimeo.com/1251050454" %}

**Fixed:** a form field on a standard Integer field, such as Number of Employees on Account or Lead, refused any number above 9 with "The number is too high." A person filling in a form could not enter a real company size, so the page could not be continued or submitted.

**Why it happened:** Flow Tool Kit sets a number field's highest allowed value from the field's precision. Salesforce describes standard Integer fields with a precision of 0, so the form allowed one digit.

**Now:** an Integer field takes any whole number with as many digits as the field holds: Number of Employees takes up to 99,999,999 (8 digits), and no Integer field is limited to fewer than 9 digits when Salesforce does not say how many it holds. Currency, Number and Percent fields keep the limits their precision and decimal places set, and a Max or Min you set on the field in the Form Builder still applies.

**Where you see it:** every form on a record page, in a flow, on an Experience Cloud site and in the Form Builder preview. The catalog templates that ask for Employees (Quote Request, Partner or Reseller Application, Demo or Consultation Request, New Client Intake, Vendor or Supplier Registration) now accept a real company size.

### An address with no Country part now shows its fields

{% embed url="https://vimeo.com/1251047247" %}

**Fixed:** an address section that asks Street, City, State and Zip code but has no Country part used to show as one empty, greyed-out box on the form: no Search For Address and none of the address fields, so the address could not be answered. Hovering it said the field was not readable for the current user, which was not the reason. The only way round it was to add a Country part.

**Now:** the address shows its Search For Address box and every part the section asks. State and Country are optional parts:

- **No Country part:** the Country box is shown locked (greyed out). The Salesforce address input always draws a Country box, so it is locked rather than hidden; nothing typed there could be saved.
- **No State part:** the State box is hidden.
- **Review screen:** a part the section does not ask is left out of the review.

Street, City and Zip code are still expected on every address section. A part the person cannot read (field-level security) still shows the locked "not readable" box, as before.

Forms with this address shape start working after the upgrade.

### Conditional logic: a rule naming a missing field no longer breaks its section

{% embed url="https://vimeo.com/1250924522" %}

A form section copied from another org (by pasting its JSON or moving a Form Template) can carry a conditional rule on a field this org does not have. Before, that one rule stopped the whole section: it stayed on its loading spinner, and every field in it was lost, on Aura and LWR sites alike.

Now the form skips that rule and renders the rest of the section. The field or section the rule controlled shows as if it had no rule, and the section's other rules keep working. The browser console names the skipped rule and the missing field, so you can find it.

To fix the skipped rule, open the form in the Form Builder and point the rule at a field this org has, or create the missing field.

No setup is needed.

Learn more: [Conditional Logic: Tips & Considerations](../form-configuration/conditional-logic.md#tips-and-considerations).

### Forms offer every gender and race choice

{% embed url="https://vimeo.com/1250929896" %}

**What changed.** The Form Submission record types **Default** and **Pre-fill Template** now carry every active value of every packaged Form Submission picklist. Before, they left some out, so a form never offered them:

| Field | Value that was missing |
|---|---|
| Contact 1 and Contact 2 Gender | Prefer to self-describe |
| Contact 1 and Contact 2 Race or Ethnicity | Prefer not to say |
| Contact 1 and Contact 2 Preferred Language | Other |
| Status | Pending Payment |
| Industry | Food & Beverage |
| Conversion Status fields | Email Sent (and In Progress on Pre-fill Template) |
| Data Conversion Tags | Contacts, Tasks, Cases, Opportunities |

**Why it matters.** A form opens its new submission on the Default record type whenever the Form Template has a Prefill Template (and when a saved submission is reopened). A respondent on such a form could not choose to self-describe their gender or decline to give their race or ethnicity, even though the fields have those choices.

**In an org that already has Flow Tool Kit.** Salesforce does not always add new picklist values to an existing org's record types during a package upgrade. The values a record type offers are its **Selected Values**, under **Edit** beside the picklist in **Setup > Object Manager > Form Submission > Record Types**, for **Default** and for **Pre-fill Template**.

### Form Builder tells you when a Field Format will not work

{% embed url="https://vimeo.com/1251101906" %}

**Fixed:** a Field Format the browser cannot read, such as `[A-Za-z -]+` (a bare hyphen inside square brackets) or `\d{5}\-\d{4}` (an escaped hyphen outside them), was saved without a word. On the form, no message showed under the field whatever was typed, and Continue or Submit then stopped the person with a "Format Error" toast that named the field but not the fix.

**Now:**

- **In Form Builder:** when you click away from Field Format, a pattern the browser cannot read shows "This pattern is invalid, so the form will skip it" right under the setting, with how to fix the usual cause (the hyphen). No toast. The message stays until the pattern works.
- **On the form:** a pattern the browser cannot read is skipped, so a person filling in the form is never stopped by it. The browser console logs one warning naming the pattern, for the admin.
- A pattern that works checks the answer exactly as before.

Learn more: [Field Format Patterns: Patterns that break](../form-configuration/field-format-patterns.md#patterns-that-break).

### Form Builder: a Form Component opened by its name now saves

{% embed url="https://vimeo.com/1251050199" %}

A Form Component record opened in the Form Builder by its name, the way the **Open in Form Builder** link and the Form Builder tab open it, now saves to its Form Component record, the same as the record's **Edit** button.

Before this fix the Form Builder treated a component opened that way as a custom metadata form. Save tried to deploy it as metadata, the deploy failed, and the Form Builder said the component was not saved and to try again. Saving again failed the same way, so the change could not be kept. Opening the component from its record page with **Edit** worked, and still does.

What changes for you: nothing to set up. Open the component however you like, change it, and click **Save**: the confirmation says the configuration is saved within the record, and the saved Form Component record opens. Custom metadata forms, and new or cloned forms, still save as metadata, as before.

### A Phone field with Phone Mask "None" no longer shows the word "none"

{% embed url="https://vimeo.com/1251087472" %}

**Fixed.** When a Phone field's **Phone Mask** was set to **None**, the empty field showed the word "none" as its placeholder, as if it were the answer. A field on mask None now shows no placeholder at all, or the **Placeholder** you set on the field, such as "Any format, with country code".

Fields on a mask are unchanged: they still show the mask as their placeholder, such as `(###) ###-####`, and your own Placeholder still replaces it.

Learn more: [Field Type Settings: Phone Masking](../form-configuration/field-type-settings.md#phone-masking).

### Number and phone fields no longer announce a false "Limit reached"

{% embed url="https://vimeo.com/1251087595" %}

A Number, Currency or Percent field, and a Phone field whose Phone Mask is set to none, told screen reader users "Limit reached. You can only use characters in this field." as soon as they typed the first character. The number in the message was missing, and typing still worked, so the message was wrong as well as confusing. Sighted users never saw it on the page, but anyone with screen reader captions turned on, such as VoiceOver's caption panel, saw it pop up like a toast.

What changes:

- **Fields with no character limit say nothing about one.** Number, Currency and Percent fields, and Phone fields with no mask, no longer carry a character limit, so the false message is gone.
- **Real limits are unchanged.** Text fields still stop at their field length, or at the lower Max you set in the Form Builder, and a masked Phone field still stops at the length of its mask.

### Form Templates cache every form, whatever its name

Flow Tool Kit keeps each form's field list and label in the org's platform cache, so a Form Template does not work them out again on every page load. A form made in the Form Builder gets a long API name (such as `FlowToolKit__Form_b6hl1ekf3_b6hl1em9e3h06o3l071d89YAA`), and for those names the cache entry was never stored: Salesforce allows a cache key of at most 50 characters, and these keys were longer. Every load of a template that used such a form paid the full cost again. In one test org, 13 of 42 forms were affected.

What changes: every form's cache key is now a short fixed-length code made from its full name, so it always fits within 50 characters. Two forms whose names differ only by an underscore, or two long names that end the same way, no longer share an entry.

What you may notice: the first load of each form and template after the upgrade is as slow as a cold load, because each cache entry is stored again under its new key. Loads after that are faster than before for templates that use Form Builder forms.

The installer already resets the form cache. After a plain or push upgrade, **Reset Form Cache** in the Form Builder warms the cache before your first visitors arrive.

Learn more: [Cache Reset](../advanced-topics/cache-reset.md).

### An edited style sheet shows at once, and a long style sheet path no longer breaks the styling

Flow Tool Kit keeps a Form Template's style sheet text in the org's platform cache, so it is not read from the static resource on every page load. Until now that cache entry did not know when the file changed: after an admin uploaded a new version of the style sheet, forms kept the old styling until someone pressed **Reset Form Cache** or the entry expired a day later.

What changes:

- **An edited style sheet is picked up at once.** The cache entry now carries the static resource's last modified time, so uploading a new version gives it a new entry and the next page load reads the new text.
- **A long style sheet path no longer breaks the call.** A style sheet inside a zip static resource with a long path (for example `Styles/brand/portal/2026/forms.css`) made a cache key longer than the 50 characters Salesforce allows, and the cache error stopped the template's style sheet from loading at all. Every style sheet cache key is now a short fixed-length code, and a cache problem falls back to reading the file.
- **Two org-wide style sheets in one static resource keep their own paths.** Each Form Style Sheet record now has its own cache entry instead of sharing one per static resource.
- **A changed section flow is picked up at once.** The cache entry that records which inputs a section flow accepts (`recordId`, `record`, button labels and the rest) now belongs to the flow's active version, so activating a new version is seen on the next load. A long flow name no longer makes two objects share one entry.

What you may notice: each page load with a Form Template style sheet or a section flow runs one small extra query to read the resource's or the flow's current version. The first load after the upgrade stores each entry again under its new key.

---

Using LWR sites? [Publish your site after upgrading](https://common-unite.gitbook.io/flow-tool-kit-or-form-and-table-builder/experience-cloud/lwr-site-component-support) so it picks up the latest package code from the LWR cache.
