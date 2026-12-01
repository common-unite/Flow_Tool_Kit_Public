# Pages And Sections

> How Form Template Pages and Sections work: ordering, configuration, and relationship to form components.

## Video Walkthroughs

{% embed url="https://vimeo.com/974649164" %}

{% embed url="https://vimeo.com/976267542" %}

![Form Builder embedded in a template page](../.gitbook/assets/form-builder-in-page.png)

## Page Structure

Each `Form_Template_Page__c` record represents one step in the multi-page form. Pages are displayed one at a time with navigation controls.

### Page Fields

| Field                 | Type     | Description                             |
| --------------------- | -------- | --------------------------------------- |
| **Form Template**     | Lookup   | Parent template this page belongs to    |
| **Position**          | Number   | Display order (sorted ascending)        |
| **Label**             | Text     | Page title shown in navigation          |
| **Active**            | Checkbox | Whether this page is included           |
| **Conditional Logic** | Text     | Conditions for showing/hiding this page |

### Page Ordering

Pages are sorted by the **Position** field (ascending numeric). Best practice:

* Use increments of 10 (10, 20, 30) to leave room for insertions
* Gaps are fine; only the relative order matters
* Duplicate positions cause unpredictable ordering

## Page Header

Each page can show its own header above its sections, set once on the page instead of faked with a section header. Open the Form Template Page record, go to the **Page Header** tab and switch on **Display Header**. The page's **Preview** on the left updates as you go.

{% embed url="https://vimeo.com/1242120985" %}

- **Header Style**: Classic, Classic Spread (icon on the right) or Stacked. Stacked is a larger display header with a pretitle, body, tags and footer; its subtitle shows above the title as the eyebrow.
- **Title, Subtitle and Header Text** are rich text and accept merge fields, such as `{{$Template.Name}}` or the page's own fields (see [Template, Page and Section Merge Fields](template-page-section-merge-fields.md)).
- **Top Margin**, **Bottom Margin** and an optional icon set the spacing. New pages default to Classic with no margins.

## Section Structure

Walkthrough: adding a section in the Page Sections configurator, picking its form component, retitling and reordering it with the preview following, and where Customize, Clone and Delete sit.

{% embed url="https://vimeo.com/1241863067" %}

Each `Form_Template_Page_Section__c` record represents one component within a page. A page can have multiple sections, each rendering a different component. A section's **Component Type** (set in the page section configurator) determines what it renders: a Field Set, Repeater, or Table form component, a **Flow** (see [Flow Sections](pages-and-sections.md#flow-sections) below), a custom **Lightning Web Component** (see [LWC Section Type](../advanced-topics/lwc-section-type.md), which can also read and write the section's related records), or static **Display Text**.

### Section Fields

| Field                  | Type   | Description                                      |
| ---------------------- | ------ | ------------------------------------------------ |
| **Form Template Page** | Lookup | Parent page this section belongs to              |
| **Position**           | Number | Display order within the page                    |
| **Form**               | Text   | QualifiedApiName of the form component to render |

### Repeater and Table Section Settings

A Repeater or Table section behaves the same in the live form and in the section's record-page preview, so what you see while building is what respondents get.

| Field | Applies to | What it does |
| ----- | ---------- | ------------ |
| **Edit Form** | Table, Repeater | The form in the row window. A Table opens it for **New**, **Edit** and **Clone**; blank means a Table shows no New, Edit or Clone, even when they are enabled. A Repeater opens it for **Edit**; a Repeater shows Edit only when **Enable Edit Action** is on and Edit Form is set. New and Clone on a Repeater add a row in place, with the section's own form. |
| **Alternate Form** | (none) | Not used. Edit Form replaced it; leave it blank. |
| **Max** | Table, Repeater | The most rows a respondent can add. Blank means no maximum. On a Repeater, the section settings refuse a Max of 0 or less, and a Repeater saved earlier with 0 or less is read as blank. A new section starts at 5. |
| **Display Row Numbers**, **Hide Column Headers**, **Hide Footer**, **Row Style**, **Prevent Column Resize** | Table | How the table looks. Each one applies in the live form as well as the preview. |
| **Disable Row Action Indicators** | (none) | Not used by page sections: a Table page section always hides row action indicators. |

#### Choosing the Edit Form

{% embed url="https://vimeo.com/1251102034" %}

Pick the Edit Form in the Form Builder instead of typing its API name:

1. Open the Repeater or Table section and click **Customize**, then **Actions**.
2. **Edit Form** sits at the top of the panel, above the New, Edit and Clone settings, because one form serves all three. Click **Select Form Component** and choose a form.
3. Click **Save**. The live form and the record-page preview open that form from then on.

The list holds the regular forms on the section's own object, the object chosen in the section's **Component** settings (Form Submission unless the section was switched to a mapped object). Table components are not offered. Actions has no object setting of its own: to list another object's forms, change the section's object first, then reopen **Customize**.

To take the row window away, clear the picker with its cross and click **Save**. A Table then shows its rows with no **New**, **Edit** or **Clone**, in the live form and the preview, and a Repeater shows no **Edit** button.

If the saved Edit Form no longer exists, or you cannot read it, the picker still shows its name, marked **(not found)**, so you can see it and choose another. It is kept as it is until you change it.

### Multiple Sections Per Page

When a page has multiple sections, each section renders its form component in order. This lets you combine form components for different objects on the same page:

```
Page: "Contact & Organization"
├── Section 1 (Position: 10) → "Contact_Info" form component (Contact object)
└── Section 2 (Position: 20) → "Org_Details" form component (Account object)
```

### Editing Sections From the Preview

On a Form Template Page record, hover over any section in the **Preview** to show a dashed box around the whole section with a toolbar in its top right corner. The toolbar works like the Form Builder's hover box and stays in step with the **Page Sections** list beside it.

![Hovering a section in the page preview shows the outline and the edit, move and delete toolbar](../screenshots/956-hover-toolbar.png)

| Control | What it does |
| --- | --- |
| **Edit Section** (pencil) | Opens that section's editor from the Page Sections list. A spinner covers the section until the editor opens. |
| **Move Section Up** / **Move Section Down** | Swaps the section with its neighbour. The preview and the Page Sections list both reorder. The first section cannot move up and the last cannot move down. |
| **Delete Section** | Asks for confirmation on the page, then removes the section from the preview and the list. **Cancel** leaves it untouched. |

![The spinner covers the section while its editor opens](../screenshots/956-edit-spinner.png)

This walkthrough moves a section up and back, cancels a delete, and opens a section's editor, all from the preview.

{% embed url="https://vimeo.com/1242002897" %}

![Delete asks for confirmation before removing the section](../screenshots/956-delete-confirm.png)

Hover works on whole sections only, never on single fields. **Clone** stays in the Page Sections list. Changes made in the list still update the preview.

## Flow Sections

A section can render a **Screen Flow** instead of a form component. In the page section configurator, set **Component Type** to **Flow**; the source field becomes a **Flow** picklist.

### Why a picklist (and what it lists)

The picklist shows **active screen flows that carry the Flow Section outputs**: `isValid`, `buttonClickedLabel` and `record`, spelled exactly so and each marked available for output. Those are the values a form reads back from a section's flow. The `(Form) Flow Section | Template` flow template (shipped in the `FlowToolKit` package) has them, so a flow built from it is listed, and so is that flow after it is deployed to another org. The template comes pre-wired with the input and output variables the form runtime exchanges with each section: `record`, `recordId`, `review`, the navigation button labels (`buttonLabel_Back` / `buttonLabel_Next` / `buttonLabel_Finish` / `buttonLabel_SaveProgress`), the current `stage` and `section` records, and `SectionQualifiedApiName`. A flow created from it drops into a page section and participates in form navigation, prefill, and review without any extra wiring.

The **`section`** input (the `Form_Template_Page_Section__c` record) is what lets a flow persist its own repeater/table rows correctly: stamp `Internal_SectionId__c = {!section.Id}` on each row so the form filters them back into this section on reload, and read `{!section.Form_Template_Page__c}` to set the resume page. The **`stage`** input (the current `Form_Submission_Stage__c`) lets a flow read or update stage progress in Stages mode.

A flow built from scratch will **not** appear unless it has those three output variables. (If a section already stores a flow name that is not listed, for example an inactive flow, it still shows in the list, labeled _"Currently selected. Not listed: it is inactive or lacks the Flow Section outputs."_, so the saved value is never lost.)

When no flow qualifies, the configurator says so under the picklist instead of showing an empty list.

### Create a new flow from the template

1. Go to **Setup → Flows → New Flow**.
2. Open the **All + Templates** tab in the flow gallery.
3. Select **(Form) Flow Section | Template** and click **Create**. This copies the template into a new flow that already contains the required input/output variables.
4. Build your screens between the template's start and output-assignment elements. **Leave the input and output variables in place**: renaming or removing them breaks the data exchange with the form.
5. **Save** and **Activate** the flow.
6. Back in the page section configurator, set **Component Type = Flow** and choose your new flow from the picklist.

> **Not seeing your flow?** Confirm it is **Active**, that it is a screen flow, and that `isValid`, `buttonClickedLabel` and `record` still exist and are **available for output**. A flow you activated a moment ago appears after you reload the page.

### Flow sections in Stages mode

A flow section works in both linear and [Stages mode](stages-mode.md). The form template passes the **effective** button labels into the flow, so they match what the runtime expects:

* **Linear mode**: `buttonLabel_Back` / `buttonLabel_Next` carry the page's configured labels. When the flow finishes, the form reads which button ended it: the Back label returns to the previous page, the Save Progress label saves in place, and any other label advances to the next page (or submits on the last page).
* **Stages mode**: the labels become **Return** (`buttonLabel_Back`) and **Mark Complete** (`buttonLabel_Next` / `buttonLabel_Finish`). When the flow finishes, the stage is marked **Done** and the user returns to the stages overview; **Return** sends them back to the overview without completing the stage.

> The `buttonLabel_Next` value feeds both the Next and Finish inputs: your flow shows **Next** on intermediate screens and **Finish** on its last screen, and finishing returns control to the form.

#### Save Progress

When **Allow Save Progress** is enabled on the template, the form also passes `buttonLabel_SaveProgress`. Add a button bound to that label in your flow and wire it to a **Screen Action** that calls your upsert (auto-launched) flow. Saving this way persists the in-progress record **without ending the flow**: the user stays on the current screen.

### Finishing and saving: the data contract

The form template hands data to the flow through the input variables and reads it back through the **output variables** when the flow finishes. A flow built from the template already has these wired; your job is to keep them populated.

**What the flow returns on finish.** When your flow completes (the user clicks the **Finish** / **Mark Complete** button), the form reads these outputs:

* **`record`**: the main `Form_Submission__c` values the section collected. The form takes back only the fields whose values differ from the `record` it passed in, so you can stamp values straight onto `record` (for example a Contact lookup and a first name). A field the respondent changes on another section after this one started is never put back to its old value.
* **`relatedRecords`**: the child rows (repeater/table) the section manages. Stamp `Internal_SectionId__c = {!section.Id}` on each so the form keeps them grouped with this section.
* **`buttonClickedLabel`**: set this to the label of the button the user clicked, exactly as the form passed it in. The form matches it against the labels it gave you: `buttonLabel_Back` goes back (or returns to the stages overview), `buttonLabel_SaveProgress` saves without advancing, and anything else is the forward action. A hard-coded label that does not match one of the inputs is treated as forward, so keep the buttons bound to the label variables.
* **`isValid`**: let the form know whether the flow's own screens validated.

**Return the saved record Ids when you upsert.** Whenever a Screen Action saves (Save Progress, or a step that writes mid-flow), assign the **Id that the upsert returns back onto the record(s) in your flow's collection**: `record.Id`, and the Id of each row in `relatedRecords`. This is required because `FlowToolKit__ExternalId__c` (the upsert key the form stamps on every row) is a **unique** field:

* The **first** save inserts the row and the database assigns it an `Id`.
* A **later** save of the same logical row must be an **update by `Id`**. If the row still has no `Id`, the platform treats it as a new insert and rejects it with `DUPLICATE_VALUE` on `FlowToolKit__ExternalId__c` (the existing row already owns that key).

> If you see `duplicate value found: FlowToolKit__ExternalId__c`, the flow saved a record but didn't capture the returned `Id` back into the collection it saves from. Add an Assignment after the upsert that copies the saved Ids back onto your record / `relatedRecords` variables.

**Restart-on-invalid behaviour.** A page can hold more sections than just the flow. When the flow finishes but **another section on the page fails validation**, the form stays on the page and the flow section **re-renders, re-prefilled with the values just entered** (rather than sitting on a blank "finished" screen). The user fixes the other section and completes the flow again. Because the form has already captured the flow's `record`/`relatedRecords`, and those rows carry their Ids once you've returned them, the re-save updates the same rows instead of creating duplicates.

## When Next or Submit Is Blocked

When a required field is empty or a value fails validation, Next, Mark Complete and Submit stay on the page. The form shows up to three toasts for the whole screen, however many forms share it (the first two problems, then a count of the rest, which is always the last toast and covers every form, repeater row and section on the screen). Each field also keeps its own red message, and from 4.46 focus moves to the first field to fix. The toasts use Salesforce's newer toast, so they show on LWR sites and embedded forms too.

- The review page lists problems from every page, each line starting with the page's label.
- When two sections on a page have a field with the same label, each line starts with its section title.
- A repeater lists each row's problems with the row number; a table with too few rows selected and a custom LWC section each add their own line.
- The same summary appears inside the review page's Edit window. A Flow Form used on its own in a Flow screen shows the toasts and the red field text only: a screen can hold several forms, and only a Form Template owns a whole page.
- The heading is the custom label `Error_Fix_Before_Submit`, so you can reword or translate it; see [Custom Labels](../advanced-topics/custom-labels.md).

Save Progress and Back never validate, so they never show it.

## Page Conditional Logic

Pages can be conditionally shown or hidden based on field values from **previous** pages.

**Supported conditions**:

* Field value equals / not equals
* Field is blank / not blank
* AND / OR combinations

**Limitation**: Conditions can only reference fields from earlier pages, not the current page or future pages. This is because the form data for later pages hasn't been entered yet.

### Example

Page 3 ("Spouse Information") is only shown when the "Marital Status" field on Page 1 equals "Married" or "Domestic Partnership".

## Section Conditional Logic

A section can show or hide as the form runs, using the same rule editor as pages. Unlike page rules, a section rule reacts straight away to fields on the same page.

Walkthrough: setting a rule in the Visibility panel, then the section hiding and coming back as an applicant answers.

{% embed url="https://vimeo.com/1241814570" %}

**Where to set it:**

* **Customize** on the section, then **Visibility**. The modal's **Save** stores the rule.
* The **Conditional Logic** tab on the section's record page.

![The Visibility panel in the Customize modal, hiding a section when Anonymous is true](../screenshots/963-section-visibility-panel.png)

Choose **Show when conditions are met** or **Hide when conditions are met**, then add conditions and combine them with AND, OR or custom logic. With no conditions, the section always appears.

**What a hidden section does:**

* The whole section goes, frame and header included.
* Its fields skip validation and drop out of the review screen, the stage drop-down, page counts, the PDF and Answers.
* Its fields save blank. If the section shows again in the same visit, the answers come back.
* Table, repeater and record card rows in a hidden section are held and nothing saves while hidden. Saved child records are removed on the next save.
* A page whose sections are all hidden is skipped like a hidden page.

On a Lightning record page the form reloads after Save, so answers held while a section was hidden do not come back after a save.

## Related Pages

* [Creating Templates](creating-templates.md): step-by-step template creation
* [Form Templates Reference](form-templates.md): screen component properties
* [Page Conditional Logic](page-conditional-logic.md): detailed conditional logic guide
* [Template, Page and Section Merge Fields](template-page-section-merge-fields.md): `$Template`, `$Page` and `$Section` values in headers and text
* [Form Template Mapping](form-template-mapping.md): put an Account, Contact or custom object form in a page section
