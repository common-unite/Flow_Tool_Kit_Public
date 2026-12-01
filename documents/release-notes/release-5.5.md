# Release 5.5

{% hint style="info" %}
**Install or upgrade:** get the latest release from the [Common-Unite install page](https://install.common-unite.com/products).

**Questions?** Ask in our [Slack community](https://common-unite.my.site.com/slack), or book a spot in our [daily office hours](https://calendly.com/common-unite/daily-office-hours).
{% endhint %}

## New features

### Attestation checks line up with the statement

{% embed url="https://vimeo.com/1249771786" %}

An attestation card (the highlighted "I certify" card for a checkbox field) now places its check by the length of its statement:

- **A one-line statement:** the check is centred beside it.
- **A statement that wraps:** the top of the check lines up with the top of the capital letters on the first line, instead of the check floating in the middle of the paragraph.

The card measures the statement in the site's own font as it shows, and checks again when the statement re-wraps on a narrower screen or the site's font finishes loading, so the check stays lined up on every theme, on a phone and on a wide screen. No setup is needed.

Also in this change: on LWR sites the card is no longer taller at the bottom than at the top. The check had kept a form field's bottom margin there.

### New docs page for the Conversion Setup action

The **Form Template | Conversion Setup** action now has its own page in the documentation. It covers what the action is for, when to use it, every input and output, and an example custom Contact step.

Custom conversion flows used to be told to call the Setup subflow first. The Overridable Conversion Flows page and the Customizing pages for NPSP and Nonprofit Cloud now say to start a custom flow with the Conversion Setup action, which is what the packaged flows do. A flow that still calls the Setup subflow keeps working, because the subflow calls the action inside.

No setup or upgrade step is needed. This is a documentation change only.

## Bug fixes

### On a phone, radio questions keep your form's choices

{% embed url="https://vimeo.com/1250705645" %}

On a phone, a picklist question shown as radios, radio buttons or path buttons now keeps the choices you set on the form, in your order and with your labels, the same as on a computer:

- **Radios stack**, one choice to a row.
- **Radio buttons wrap** onto more rows when they do not fit across.
- **Path buttons become a dropdown** of your form's choices, because a path cannot wrap.

Before this fix, all three turned into the standard Salesforce field input on a phone. It listed every active value of the picklist field under the field's own labels, so a respondent on a phone could see, and save, a choice your form never offers. For example, a Preferred language question limited to English, Spanish, Vietnamese and Other showed every language in the field, and a phone type question labelled Cell phone and Home phone showed Work, Mobile, Home and Other instead. A draft saved on a phone with one of those extra values then opened on a computer with the question blank.

The form now measures its own width instead of asking what kind of device it is on. The narrow layout applies whenever the form is 480 pixels wide or less: on a phone, in a narrow column of a Lightning page, or in a narrow browser window. It works the same on Aura sites and LWR sites, and it follows the form as the window is resized.

What stays the same:

- **In a wider form, nothing changes.** Radios, radio buttons and path buttons look and work as before.
- **Dependent picklists still follow their controlling field**, within your form's choices.

### Repeater and table rows from guest and embedded forms convert on the first pass

{% embed url="https://vimeo.com/1249150513" %}

When someone fills in a form as a guest on an Experience Cloud site, or through an embedded form on your website, the rows they add to a repeater or a table now convert in the same run as the rest of the submission. Each household member, attendee or line becomes its record right away, and the submission reads **Complete** only after its rows have converted.

Since version 5.3.0.2, these rows were created during conversion but never converted: the submission read **Complete** while every row stayed **Ready**, and nothing happened until someone reprocessed the submission. Signed-in respondents were not affected, because their rows are saved before conversion starts.

What stays the same:

- **Conversions still run one at a time.** Two submissions for the same new person still never both create that person.
- **Signed-in forms convert exactly as before.**
- A row the respondent removed before submitting is deleted and is never converted.

### Repeater and table rows fill their mapped fields

{% embed url="https://vimeo.com/1249150148" %}

Field mappings on a repeater or table section now reach the records each row creates. On a household registration, for example, every household member's Contact now gets the Age, Relationship and Special Diet the person entered in that member's row.

Before, each row converted and its Contact (or other record) was created, but the section's field mappings never applied, so those mapped fields stayed blank while the row itself held the answers. A row is saved without a Form Template of its own, and the **Apply Submission Field Maps** step only looked at the row's own template, so it found no mappings. The step now uses the parent submission's Form Template when a row has none, the same way the rest of the conversion already finds a row's settings. This covers guest and embedded forms, where a row first points at its parent through a saved Id, as well as signed-in forms.

What stays the same:

- **The Transform still wins.** A value your conversion already set on the record is never replaced by a mapping.
- **A row still applies only its own section.** The parent's other sections never fill a row's record.
- **Main submissions are unchanged.** They apply every mapped section of their own template, as before.
- Every conversion step that uses Apply Submission Field Maps gains the fix: Upsert Contact, Upsert Account, Upsert Lead, Process Case and Process Opportunity, and the extension packages' steps that call it.

### A conversion that cannot reset its submission now says so

When a conversion starts, it first resets the submission: every conversion status field goes back to Ready, Conversion Status reads In Progress, and a Start row is added to the conversion log. If Salesforce refused that save, for example because of a validation rule, a locked record or a field the running user cannot edit, the conversion carried on with nothing in the log. The submission kept the statuses from its last run, so the steps could skip work or stop, and nothing said why.

Now a submission whose reset, or whose Start row, cannot be saved gets an Error row in its conversion log, and its Conversion Status reads Error. The row names the save error in Salesforce's own words, for example:

"⛔ The conversion could not start cleanly on this submission. Resetting its conversion statuses to Ready failed, so its steps would read the statuses left from the last run: Program is required before a conversion (FIELD_CUSTOM_VALIDATION_EXCEPTION). Fix the cause (a validation rule, a locked record, or access the running user lacks) and reprocess."

What stays the same:

- **The rest of the batch still converts.** When several submissions start together, only the one that failed is marked Error; the others reset and convert as before.
- **No setup is needed.** Fix the cause the row names, then reprocess the submission.

### Repeater and table rows: safer unpacking during conversion

When a form with a repeater or table is submitted, its rows can travel to the conversion as a list saved on the submission (the Internal Additional Data field), and the **Deserialize Additional Data** step turns that list into Form Submission rows. A code review found three weak spots in that step; none was reported by a customer.

**Every row is saved, whatever ids it carries.** Rows written by an API, an import or a custom flow can arrive without a Unique Id, an External Id or an Id. Before, those rows overwrote one another and only the last was saved. Rows from a Flow Tool Kit form always carried a Unique Id, so forms were not affected.

**A row can only change or delete a row of its own submission.** The list is written in the respondent's browser. A row that names a Form Submission belonging to another submission is now left out, and a row is always saved under the submission being converted.

**Reprocess works after a failed save.** If a run deleted the rows a respondent removed and then failed while saving the others, every later Reprocess failed on the rows that were already gone. Those rows are now skipped.

**Large households and tables convert in one run.** Apply Submission Field Maps read the row, its parent and the parent's Form Template separately for every row, which took a submission with about 20 rows to the query limit. It now reads the row once and a shared parent once per run, and reads all of them with the running user's access.

The **Deserialize Additional Data** flow is unchanged. The fix is in the action it calls, so a copy of the flow you have customised gets it too. No setup is needed.

### Review Screen: sections with errors stay readable

When Submit is blocked, the Review Screen marks each section that still needs attention. That mark is now a thin error border with a light red tint, so the questions and answers inside stay easy to read.

Before, on a form running inside a screen flow (and other pages that use the older Salesforce styling), the whole section was filled with solid dark red, which hid its labels and values. Pages on the newer Salesforce styling already looked right; now every page shows the same border and light tint.

The tint follows the form's own error colour, so a Form Style with a custom danger colour is respected.

### Record Picker placeholder lines up on LWR sites on a phone

On an LWR site viewed on a phone, an empty Record Picker field now has the same left padding as the other fields on the form. Before, the placeholder text ("Search Accounts...") started right on the field's border.

The padding follows the form's own input padding, so a Form Style that changes it applies to the Record Picker too. A field with a record already picked looks the same as before, and so does the Record Picker on a desktop, on Aura sites and in Lightning Experience.

### The installer's cache step resets the whole Flow Tool Kit cache

The installer's cache step is now **Reset the Flow Tool Kit cache** and does what Reset Form Cache in the Form Builder does: it clears and rebuilds the cache for every form, theme and flow after an install or upgrade. Before, it cleared only the cached list of themes.

Old nightly cache schedules (**Cache_FlowToolKit_Components**, created by older installers) also run the full cache reset and flow warm-up again after this upgrade, with no admin action.

### A Log action with a Record Id that is not an Id now says so

A success Log action whose **Record Id** is not an Id no longer fails in silence. One example is a Create Records element that creates from a record variable, which returns `true`. The step stops there, and an Error row names the value, the lookup and the fix, which is `{!Variable.Id}` for that kind of element.

The Log action's property editor flags that kind of Record Id with "This is an invalid reference" and clears it, and Finish names the fields still in Error.

Learn more: [Submission Conversion: Record Id must be the new record's Id](../form-template-framework/submission-conversion.md#record-id-must-be-the-new-records-id).

---

Using LWR sites? [Publish your site after upgrading](https://common-unite.gitbook.io/flow-tool-kit-or-form-and-table-builder/experience-cloud/lwr-site-component-support) so it picks up the latest package code from the LWR cache.
