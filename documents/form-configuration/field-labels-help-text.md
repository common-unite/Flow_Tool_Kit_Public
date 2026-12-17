# Field Labels Help Text

> Customize label position, size, and text; use merge fields for dynamic labels, override help text, and add prepend/append indicators.

## Video Walkthrough

{% embed url="https://vimeo.com/936477338" %}

## Overview

Flow Tool Kit gives you full control over field labels and help text. Override the default label from the object schema, change the position, inject dynamic merge fields, add prepend/append text, and customize help text, all from the Form Builder.

## Label Position

| Position              | Description                      |
| --------------------- | -------------------------------- |
| **Default / Stacked** | Label above the field (standard) |
| **Inline**            | Label to the left of the field   |
| **None**              | Label hidden entirely            |

![Label position options in Form Builder](../.gitbook/assets/label-position-options.png)

## Label Size & Alignment

* **Label Size**: Default, Medium, or Large
* **Center Label**: Toggle to center the label text above the field

## Custom Label Override

Type a custom label to replace the one from the object schema. The field still maps to the original object field.

{% hint style="info" %}
Salesforce limits field labels to 40 characters. The custom label override **removes this limitation**: enter labels of any length.
{% endhint %}

### Rich Text Labels

Custom Label is a rich text editor. Click into it on the field's **Labels** tab and the toolbar opens: font, size, colour, bold, italic, underline, lists, alignment and links. Format only the words that need it; the rest of the label keeps the theme's label style, which is already bold, so italics or a colour stand out more than bold.

{% embed url="https://vimeo.com/1242111039" %}

- Help text added on the same tab shows as a bubble right after the label, however the label is formatted.
- A few places show the label as plain text, without its formatting: validation summary lines, preset amount and record picker placeholders, and selector labels.

### HTML in Labels

Custom labels support HTML for styling. For example:

```html
<span style="color:red">Required: Household Name</span>
```

This also works with custom stylesheet injection via static resources for org-wide label styling.

## Merge Fields

Use `{{fieldName}}` syntax in labels, placeholders, and help text to inject live values from other fields on the form.

| Merge Field         | What It Injects                                                                                                                 |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `{{FirstName}}`     | Current value of the FirstName field (updates in real-time as the user types)                                                   |
| `{{Label}}`         | The field's schema label (from the object definition)                                                                           |
| `{{HelpText}}`      | The field's schema help text                                                                                                    |
| `{{fieldnumber}}`   | The field's position among **visible** fields (1, 2, 3…; renumbers automatically when conditional logic hides or shows fields) |
| `{{sectionnumber}}` | The section's position among visible sections (dividers and illustrations don't count)                                          |

![Merge field in a custom label](../.gitbook/assets/merge-field-in-label.png)

{% hint style="info" %}
Merge fields also work inside **picklist option labels**: rename any picklist or multiselect option per form, including dynamic wording that re-resolves as the respondent answers. See [Picklist Option Labels](picklist-option-labels.md).
{% endhint %}

### Common Merge Field Patterns

**Placeholder-as-Label**: Set label position to **None** and use `{{Label}}` as the placeholder text. The label appears inside the input field and disappears when the user starts typing.

**Help Text as Label**: Use `{{HelpText}}` in the custom label to display the field's help text as the label. This is useful for Translation Workbench users: help text fields support longer descriptions than labels, and translations apply automatically.

**Numbered Questions**: Use `Question {{fieldnumber}}: {{Label}}` as the custom label to auto-number survey questions. Numbering is scoped to each form component and skips hidden fields, so questions never show gaps and re-flow when fields are reordered or conditionally hidden. Repeating sections number each instance from 1. `{{fieldnumber}}` and `{{sectionnumber}}` work in labels, help text, prompts, and placeholders.

This video numbers three survey questions, then moves one and the numbers follow:

{% embed url="https://vimeo.com/1242109232" %}

### Formatting Merge Values

A merge field shows a value the way Salesforce stores it: `1250.5`, `2026-07-26`, `2026-07-26T22:45:00.000Z`. Add a format in front of the field name, inside the braces, and the form shows a friendly value instead: `{{$currency.Amount__c}}` shows `$1,250.50`.

This video types each format into a field's label in the Form Builder and shows the result live in the preview:

<!-- walkthrough: merge-value-formats (all nine formats); its Vimeo embed goes here when the release copy is published -->

{% embed url="https://vimeo.com/1242117854" %}

#### Every format

| Format | Use it on | Shows | Example (English, United States) |
| --- | --- | --- | --- |
| `{{$currency.Amount__c}}` | Currency and Number fields | The value as money, with the currency symbol, thousands separator and two decimals | `$1,250.50` |
| `{{$number.Hours__c}}` | Number, Currency and Percent fields | The value with a thousands separator | `1,250.5` |
| `{{$number.Hours__c.toFixed(2)}}` | Number, Currency and Percent fields | The value with a thousands separator and exactly that many decimals (here two) | `1,250.50` |
| `{{$date.Event_Date__c}}` | Date and Date/Time fields | The date spelled out | `July 26, 2026` |
| `{{$dateShort.Event_Date__c}}` | Date and Date/Time fields | The date in numbers | `7/26/2026` |
| `{{$datetime.Starts__c}}` | Date/Time fields | The date spelled out, and the time | `July 26, 2026 at 3:45 PM` |
| `{{$time.Starts__c}}` | Date/Time fields | The time only | `3:45 PM` |
| `{{$due.Deadline__c}}` | Date and Date/Time fields | How far off the date is, in whole days | `Due in 3 days`, `Due tomorrow`, `Due today`, `Due yesterday`, `Due 2 days ago` |
| `{{Phone__c.replaceAll('.','-')}}` | Text fields, or any value read as text | The value with every copy of the first text swapped for the second | `555.010.4477` shows as `555-010-4477` |

The exact punctuation, month names and date order follow the viewer's language and locale, so one form reads naturally for every audience. The `$due` wording comes from custom labels (`Merge_Due_In_Days`, `Merge_Due_Tomorrow`, `Merge_Due_Today`, `Merge_Due_Yesterday`, `Merge_Due_Days_Ago`), so Translation Workbench can translate it.

#### Add a format in the Form Builder

1. Select the field whose value you want to show and click **Copy merge field** (the `{ }` button at the top of its editor). It copies the plain merge field, such as `{{Amount__c}}`, with no format.
2. Select the field whose label (or help text, placeholder or prompt) should show the value; it can be the same field. Open its **Labels** tab.
3. Paste the merge field into **Custom Label** (or the help text, placeholder or prompt).
4. Type the format just inside the opening braces, with its dot: `{{` + `$currency.` + `Amount__c}}`. For `toFixed` and `replaceAll`, type them just before the closing braces instead.
5. Click outside the box. The preview applies the label; type a value into the field in the preview to see it formatted.

Copy merge field always copies the plain `{{Field__c}}`; the format is typed by hand.

#### Where merge values work

The formats work anywhere a merge field does:

* Field custom labels, help text, placeholders, prompt messages, and prepend and append text
* Display text and rich text on a form, and picklist option labels and descriptions
* Section titles and subtitles, and header and banner text
* On a Form Template: page titles, page details and footers, section header titles, subtitles and text, and the confirmation message

#### Empty values and other rules

* **An empty value shows nothing.** The merge field disappears from the text, so write the text around it to read well either way. `$number` is the one exception: an empty value shows `0`.
* **A value the format cannot read is shown as it is.** `$currency` and `$number` leave text that is not a number unchanged; the date and time formats leave a value that is not a date unchanged; `$due` shows nothing.
* **Time fields:** `$time` and `$datetime` read Date/Time fields. A Time field's value (`15:45:00.000Z`) is shown as stored, so use a Date/Time field when the form needs a friendly time.
* **Date fields never shift a day:** a `2026-07-26` value shows as July 26 in every time zone. `$datetime` and `$time` show the time in the viewer's time zone.
* **Currency** uses the org's currency in a single-currency org, or the viewer's currency in a multi-currency org.
* **`replaceAll`** takes two pieces of text, each in single or double quotes, and neither may be empty or contain a quote. It works on a plain merge field: it cannot be combined with a format such as `$number`.
* **One format per merge field.** To show one value two ways, use the merge field twice, as in `{{$date.Event_Date__c}} ({{$dateShort.Event_Date__c}})`.

## Prepend & Append Text

Add text or symbols before or after the input field:

* **Prepend Text**: Displayed before the input (e.g., `$` for currency fields)
* **Append Text**: Displayed after the input (e.g., `%` or unit abbreviations)

![Prepend and append text on a field](../.gitbook/assets/prepend-append-text.png)

## Help Text

By default, help text comes from the object schema and displays as a tooltip icon.

| Setting               | Description                                    |
| --------------------- | ---------------------------------------------- |
| **Custom Help Text**  | Override the schema help text with custom text |
| **Disable Help Text** | Toggle to hide the help text tooltip entirely  |

### Help Text + Merge Fields

Use `{{HelpText}}` in a custom label or prompt message to repurpose the schema help text. Combined with **Disable Help Text**, this moves the help text from a tooltip to the label or prompt, making it always visible.

## Tips & Considerations

* **Merge fields are live**: `{{FirstName}}` updates in real-time as the user types in the FirstName field. This enables personalized labels and prompts.
* **Translation Workbench compatibility**: the `{{HelpText}}` merge field pattern lets you use longer, translatable descriptions from the help text field as labels, with automatic translation support.
* **HTML requires care**: while HTML in labels is powerful, use it sparingly. Broken HTML tags can affect form rendering.
* **Prepend/Append vs. Label**: use prepend/append for short indicators ($, %, units). Use custom labels for longer descriptive text.

## Related Pages

* [Input Field Configuration](input-field-configuration.md): field configuration overview
* [Prompt Messages](prompt-messages.md): rich text prompts on field focus
* [Template, Page and Section Merge Fields](../form-template-framework/template-page-section-merge-fields.md): `$Template`, `$Page` and `$Section` merge fields for Form Template headers and text
* [Themes, Labels & Styling](themes-labels-styling.md): theme-level label and translation configuration
* [Field Width & Responsiveness](field-width-responsiveness.md): label position affects layout at different widths
