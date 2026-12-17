# Field Type Settings

> Configure display overrides and type-specific settings for boolean, phone, string, textarea, number, checkbox, picklist rating, and signature pad fields.

## Video Walkthroughs

{% embed url="https://vimeo.com/756782647" %}

{% embed url="https://vimeo.com/800580074" %}

## Overview

Flow Tool Kit lets you override how standard Salesforce field types display on your forms. Convert a boolean toggle into radio buttons, transform a picklist into a star rating, or turn a rich text field into a signature pad, all through the Form Builder without code.

## Boolean / Checkbox Fields

By default, boolean fields display as a modern **toggle switch**. You can override the display type in the field's **Checkbox Override Setting**:

| Display Type         | Description                                                                                                        |
| -------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **Toggle** (default) | Modern toggle switch component                                                                                     |
| **Checkbox**         | Traditional small checkbox                                                                                         |
| **Picklist**         | Dropdown with True/False options                                                                                   |
| **Radio**            | Radio button group with True/False options                                                                         |
| **Buttons**          | Button group (same as picklist button overrides)                                                                   |
| **Attestation**      | Consent/certification card: a checkbox beside a rich-text statement in a brand-themed box that fills when checked |

![Boolean display type options](../.gitbook/assets/boolean-display-types.png)

### Unanswered Boolean questions

A Boolean displayed as a picklist, radio, buttons or attestation is a question with a Yes and a No, and it can be required. It shows nothing selected while the record holds no value, and shows No only when the record holds `false`: a value an admin set on purpose, or one a previous save committed. The one place a stored `false` is not an answer is a Prefill Template record, where a checkbox the admin never ticked is stored as `false` because a checkbox cannot be empty; the form drops those when it seeds a new submission, so the question opens unanswered. A ticked box on the Prefill Template still carries through as a deliberate Yes.

A saved submission that is reopened keeps every stored `false`, so a required question that must survive Save Progress unanswered needs a picklist field with Yes and No values rather than a checkbox.

### Custom True/False Labels

When using Picklist, Radio, or Buttons display types, you can override the option labels (for real picklist and multiselect fields, see [Picklist Option Labels](picklist-option-labels.md) for per-value custom labels with merge-field support):

* **True Label Override**: e.g., "Yes", "Agree", "Accept"
* **False Label Override**: e.g., "No", "Disagree", "Decline"

The underlying value is always boolean `true`/`false` regardless of the display label.

![Checkbox options override with Yes/No labels](../.gitbook/assets/checkbox-options-override.png)

### Making Booleans Required

The toggle and checkbox display types have a UX limitation with required fields: they default to `false`, so "required" effectively means "must be true." Use the **Picklist** or **Radio** display type instead: the field loads with no value selected, so requiring a selection forces an intentional choice between true and false.

### Attestation Selector

The **Attestation** display type renders a boolean as a consent/certification **card**: a checkbox sits beside a rich-text statement inside a bordered box, and the whole card is clickable. When the user checks it, the card fills with your brand color so the agreement visibly stands out.

This video turns a waiver checkbox into an attestation card with a formatted statement, then checks it:

{% embed url="https://vimeo.com/1242114702" %}

Unlike the other display types, Attestation replaces the plain **Custom Label** with a **Rich Text Label** field: write the full attestation statement (formatting, links, and merge fields) there. When you choose Attestation, the Form Builder hides the label, help text, prepend/append, and prompt inputs, since the rich-text statement is the only visible content. Leave the rich text blank and the field's standard label is used instead.

![A checked attestation card on a branded form](../.gitbook/assets/188-attestation-selector.png)

The card's border and fill follow your org's brand color across internal Lightning, Aura, and LWR Experience Cloud sites. The underlying value is still a boolean `true`/`false`.

When the statement fits on one line, the check is centred beside it. When the statement wraps onto more lines, the top of the check lines up with the top of the capital letters on the first line, so it reads as the start of the paragraph. The card measures the statement in the site's own font as it shows, and checks again when the statement re-wraps (a narrower window, a phone) or the site's font finishes loading, so the check stays lined up on every theme and at every width.

## Phone Fields

{% embed url="https://vimeo.com/936810577" %}

### Phone Masking

Phone masking is **enabled by default** with US standard format: `(XXX) XXX-XXXX`. Users type digits only; parentheses, spaces, and dashes are inserted automatically.

![Phone masking auto-format in action](../.gitbook/assets/phone-masking-auto-format.png)

![Phone masking configuration in Form Builder](../.gitbook/assets/phone-masking-config.png)

### Phone Mask Formats

| Format                | Example                                 |
| --------------------- | --------------------------------------- |
| US Standard (default) | `(555) 555-5555`                        |
| Dashes Only           | `555-555-5555`                          |
| Additional formats    | Available in the Phone Masking picklist |
| None                  | Disables masking; accepts any input, and the field shows no mask placeholder |

### Phone Validation

* **With masking enabled**: Min/max length is enforced automatically. Users cannot submit a partial phone number.
* **With masking disabled**: Use the **Field Format (Regular Expression)** field and **Custom Formatting Alert Message** for custom phone validation.
* **Placeholder**: A masked field shows its mask as the placeholder, such as `(###) ###-####`, so users know the expected format. A field on mask **None** shows no placeholder unless you set one in **Placeholder**, such as `Any format, with country code`. Your own Placeholder always replaces the mask.

{% hint style="info" %}
If you need a phone format not in the list, contact Common Unite to request new masking formats in a future release.
{% endhint %}

## String & Email Fields

{% embed url="https://vimeo.com/936775504" %}

### Length Validation

* **Minimum Length**: Validates on blur; shows "entry is too short" error if below the minimum.
* **Maximum Length**: Defaults from the object schema. Can be overridden to a shorter value. Input stops at the limit; users cannot type beyond it.

![String min/max length configuration](../.gitbook/assets/string-min-max-config.png)

### Regex Pattern Validation

Enter a regular expression in **Field Format** and a user-friendly message in **Custom Formatting Alert Message**. The error displays when the value doesn't match the pattern on blur.

**Example**: Email field with regex `.*@salesforce\.com` shows "You must provide a Salesforce email" when a non-Salesforce email is entered.

## Text Area & Long Text Area Fields

{% embed url="https://vimeo.com/936783951" %}

* **Character Counter**: Automatically displays as the user types (e.g., "7 of 200"). No configuration needed.
* **Minimum / Maximum Length**: Same as string fields. Override the schema default maximum to a lower value.
* **Minimum / Maximum Height**: Set CSS height values (e.g., `250px`) to control the textarea size. Minimum Height sizes every text area. Maximum Height applies to read-only display and to the rich text editor; an editable plain text area keeps its native sizing and resize grip (#933).

### Text (String) fields as a Text Area

Any standard Text field can render as a multi-line text area: set **String Display Type** to **Text Area** in the field's String Override Settings. The character counter, minimum/maximum length, and the height controls all apply, so a 255-character field can collect a short paragraph without switching the schema to a Long Text Area.

### Read-only long text: clamped scroll box

Set a **Maximum Height** on a long text or rich text field and its **read-only** rendering (review screens, read-only forms, formula-driven rich text output) clamps to that height inside a bordered, scrollable box. Very long content stays visually contained with an obvious scroll affordance instead of stretching the page. Edit mode is unaffected beyond the standard textarea sizing.

## Number Fields

Number, currency, and percent fields can render as something more interactive than a plain input. Select the field and choose a **Number Display Type** in Number Override Settings:

This video sets Employees to a Stepper, then a Slider, and gives Annual Revenue preset amount chips with an Other option:

{% embed url="https://vimeo.com/1242090622" %}

| Display Type       | Description                                                                                     |
| ------------------ | ----------------------------------------------------------------------------------------------- |
| **Default**        | A standard number input.                                                                        |
| **Stepper**        | Minus and plus buttons flank the formatted input.                                               |
| **Slider**         | A draggable range; uses the field's Min/Max (0 to 100 when unset).                              |
| **Preset Amounts** | Quick-pick amount chips you define, with an optional custom-value input.                         |

The field's currency or percent formatting applies in every mode, and the standard field toolkit (custom labels, help text, required, prompts, sizing) works throughout. Formula fields are read-only, so they never offer these overrides.

### Min, Max, and Step

The field's **Min** and **Max** values bound the stepper's clamping and the slider's range. The **Step** value sets how much the Stepper buttons and Slider move per step: set Step to `1` so a stepper counts by whole dollars instead of pennies. Step is an increment only: it never restricts what a respondent can type, so a Step of 5 still allows 12.50 to be entered directly.

![A stepper with Min 1, Max 100, and Step 1 incrementing the Quantity field](../.gitbook/assets/254-number-stepper-demo.gif)

A slider with no Min/Max set runs 0 to 100; setting Min and Max (and an optional Step) reshapes the range and its granularity.

![A percent slider bounded 0 to 100 with a Step of 10](../.gitbook/assets/254-number-slider-demo.gif)

### Preset Amounts

Choose **Preset Amounts** and click **Edit Preset Amounts** to open the editor. Each preset is a label/value pair: the label is the chip respondents see, the value is the number saved into the field. Reorder or delete rows, and turn on **Allow Custom Values** to offer an **Other** chip:

* Selecting **Other** reveals a free-entry input (its placeholder defaults to "Custom {label}", overridable via the field's Placeholder setting).
* A value that matches no preset automatically selects **Other** and shows the input, so a prefilled or unusual amount is never orphaned.
* On narrow containers (a small device or a cramped page column) the chips and the custom input each take a full row; on wider layouts the chips take about three-quarters of the width with the input beside them.

## Picklist Rating Selector

{% embed url="https://vimeo.com/775921691" %}

Convert any picklist field into an interactive star/icon rating selector by selecting **Icon Buttons** as the display type override.

![Icon buttons rating selector](../.gitbook/assets/icon-buttons-rating.png)

### Rating Configuration

| Setting                 | Description                                                    |
| ----------------------- | -------------------------------------------------------------- |
| **Selected Icon Color** | Color of selected icons (e.g., green, gold)                    |
| **Icon Size**           | Size of the rating icons                                       |
| **Icon Type**           | Which icon to use: star/favorite (default), smiley faces, etc. |
| **Label Alignment**     | Center, left, or right alignment of the question text          |
| **Label Size**          | Adjustable label size to emphasize the question                |

The number of icons matches the number of picklist values. Hovering over an icon shows the picklist value label. Selecting an icon lights it up along with all icons to its left (standard rating behavior). The underlying data is still a standard picklist value, integrating with Salesforce reporting.

## Survey Buttons

Render any picklist as **vertical, full-width option cards** with the look and feel of a modern survey tool: each option is a large tap-friendly card with a radio indicator, and the selected card outlines and tints with your org's brand color.

Select a picklist field and set **Picklist Display Type** to **Survey Buttons** in Picklist Override Settings:

This video switches a picklist to Survey Buttons, then to Visual Picker (it starts at 0:55):

{% embed url="https://vimeo.com/1242095057" %}

* Works at every form width: the buttons wrap, making it a strong default for mobile-first forms.
* The full picklist toolkit applies: subset and reorder options with Override Available Picklist Options, relabel them with [Picklist Option Labels](picklist-option-labels.md), and use required, help text, and conditional rules as usual.
* Selecting a card stores the standard picklist API value; clicking the selected card again clears a non-required field.
* [Likert Matrix sections](likert-matrix-sections.md) reuse this exact rendering for their stacked mobile layout, so surveys look consistent across the whole form.

![Survey Buttons rendering a Conversion Status picklist as option cards](../.gitbook/assets/246-survey-buttons.png)

## Multiselect Picklist Fields

Multiselect picklist fields render in four display types - **Multiselect Checkbox**, **Multiselect Checkbox (w/ Select All)**, **Multiselect Badge**, and **Combobox** - plus the **Visual Picker**. All of them share the behaviors below.

### Read-only Display

By default a multiselect that is read-only shows only its selected values, or *None Selected*: selected pills for the badge display type, checked boxes for the checkbox types. That is the display every existing org was built on, so it stays the default.

An org can switch to showing every value. In Setup, open **Custom Settings**, then **Flow Tool Kit Settings**, then **Manage**, and turn on **Multiselect: Show All When Read Only** at the organization level (or for a profile or user, since the setting is hierarchical). With it on, a read-only multiselect shows all of its values: the badge and standard types render every value as a pill with the selected ones in the brand colour and the rest greyed, and the checkbox types show every box with the selected ones checked. It applies wherever a multiselect is read-only, whether a conditional logic rule set it Read Only, the field is marked read-only in the component, the field cannot be updated, or the whole form is placed read-only.

### Exclusive Values

Some answers rule out every other answer. When a multiselect option's value matches one of the exclusive values below (matching is case-insensitive), selecting it **clears every other selection and locks the remaining options** until it is unchecked:

- `None of the Above`
- `None`
- `Prefer not to say`
- `Prefer not to answer`
- `Prefer not to disclose`
- `Not Applicable`
- `N/A`

No configuration is needed - name the picklist value one of these and the behavior applies automatically in every display type. Two exclusive values in the same picklist mutually exclude each other by the same rule.

![Selecting Prefer not to say clears and locks the other options](../.gitbook/assets/305-exclusive-multiselect-values-demo.gif)

### All of the Above

`All of the Above` works in reverse: selecting it selects **every non-exclusive option**, exactly like the Select All button, and unchecking it clears the selection.

### Select All and Exclusive Values

The **Multiselect Checkbox (w/ Select All)** display type hides its synthetic Select All button whenever the picklist contains an exclusive value - Select All and "Prefer not to say" could never sensibly coexist. Remove the exclusive value from the picklist and the button returns.

## Dynamic Selector Overrides

Certain fields are really references in disguise: a text field that stores an SLDS icon name, an email template, a public image asset, or a style sheet. When a field's **API name** signals one of these purposes, Form Builder dynamically offers the matching selector as a display type, and the respondent (usually an admin filling out a configuration form) picks from a real list instead of typing a raw value.

| Selector | Offered when the API name contains (case-insensitive) |
| --- | --- |
| **Icon Selector** | `icon` |
| **Email Template Selector** | `emailtemplate`, `email_template` |
| **Image Asset Selector** | `bannerimage`, `banner_image`, `tileimage`, `tile_image`, `imageasset`, `image_asset`, `assetfile`, `asset_file` |
| **Style Sheet Selector** | `stylesheet`, `style_sheet` |

The option appears in the field's display-type dropdown (String Display Type for text fields, Picklist Display Type for picklists) only when the name matches, the field is updateable, and a text field is at least 40 characters long. Fields named with `formqualifiedapiname` are related but different: they always render the form component selector automatically, with their own Form Selector Settings (target object and table-component toggle), and never show display-type overrides.

A few behaviors to know:

* The selector writes a plain text or picklist value into the field, and the value saves with the form like any other answer. Nothing writes to the record until the form itself saves.
* The full field toolkit applies: custom labels with merge fields, label size and position, help text, and the required flag all render through the standard label pipeline.
* The icon selector offers the complete current SLDS icon set across the utility, standard, custom, and doctype groups.

Turn any picklist or multiselect picklist into a grid of **selectable cards**. A card with an SLDS icon holds the icon, the option's label and its description, and is only as tall as they need; an option with no icon or image is a plain text card. A card with one of your org's public image assets shows the image, and hovering it fades the image into the option's label (phones show the label as an always-on caption instead). Selected cards outline and tint in your org's brand color.

{% embed url="https://vimeo.com/1242095057" %}

Set **Picklist Display Type** to **Visual Picker** in Picklist Override Settings, then click **Customize Visual Picker** to map each option:

* **Type** picks the media per option. **Icon** (the default) opens the icon picker with its standard, custom, and doctype groups; leave it empty for a text-only card. **Image Asset** lists the org's public image assets, scaled to fit the card.
* **Custom Label** works exactly like Override Option Labels, which this modal replaces while Visual Picker is active: saved values keep their API names, empty inputs keep the default label, and merge fields are supported. The label is what the card shows (on an image card, what the hover reveal or the phone caption displays).
* **Score** and **Description** work as in Override Option Labels. A description shows on the card under the option's label, which then stays visible. See [Option descriptions](picklist-option-labels.md#option-descriptions).

![Mapping icons, image assets, and custom labels per option in the Customize Visual Picker editor](../.gitbook/assets/247-visual-picker-modal-demo.gif)

A few behaviors to know:

* **Column(s) Size** shapes the card grid exactly as it does for radio options: auto gives four cards per row on desktop, or choose 1 through 12 columns. In a narrow form (480 pixels or less, as on a phone), icon and text cards go one per row with the icon left of the text; image cards go two per row.
* **Override Available Picklist Options** subsets and reorders the cards, and icons paint in the org brand color in every context (internal, Aura sites, and LWR sites).
* Multiselect fields render the same cards with checkbox behavior so several stay selected; on a single picklist, clicking the selected card again clears a non-required field.
* Options without a mapped icon or asset fall back to a neutral icon, so a newly added picklist value never renders an empty card.

![Choosing the column count and subsetting which options appear](../.gitbook/assets/247-visual-picker-columns-demo.gif)

## Advanced Picklist

{% embed url="https://vimeo.com/1254715207" %}

The Advanced Picklist is a searchable list with optional icons and groups. For a long single picklist, such as a list of countries, the person types in the box to filter the list instead of scrolling. Typing "ger" narrows a 250-country list to the few that match, in the order you set.

Select a picklist field and set **Picklist Display Type** to **Advanced Picklist** in Picklist Override Settings. It is offered for single picklists; a multiselect picklist already has its own **Combobox** display type.

* **Typing filters the list.** The text matches anywhere in an option's label or description, and in its group name, so typing "europe" lists every value in your Europe group. When nothing matches, the list says "No matches".
* **Required works as on any field.** An empty required Advanced Picklist shows "Complete this field." and stops Submit or Next, like every other field. The form moves to the field with its list closed, so the message stays in view; a click, typing or an arrow key opens the list.
* **It follows a controlling field.** On a dependent picklist (a State or Province that depends on Country), the list shows only the values for the Country chosen and changes when the Country changes. With no Country chosen, or a Country that has no values, the box is read-only.
* **The full picklist toolkit applies:** subset and reorder the values with Override Available Picklist Options, relabel them with [Picklist Option Labels](picklist-option-labels.md), and use help text and conditional rules as usual. The default placeholder is "Type to search...", and the Placeholder setting replaces it.
* **Screen readers** hear the field's label, the number of matches as the person types, the highlighted option as the arrow keys move, and the error when the field is required and empty.
* **On a tablet or phone** the list opens above the box when the on-screen keyboard leaves too little room below it, so it never sits under the keyboard.

### Icons and groups

Click **Customize Advanced Picklist** to give each value an icon, a group, a custom label or a description. The button shows how many values have an icon or a group.

* **Icon** shows beside the value's label in the list, and in the box once the value is chosen. Icons are SLDS icons; values without one show as usual. To remove a value's icon, clear its icon name and save, as in any other icon box in the Form Builder.
* **Group** puts values with the same group name under one heading, in the order the group's first value appears in your list. Values with no group come first, under no heading. The Group box is plain text: type or paste the group name on each value. A name typed in another case or spacing ("EUROPE ") is saved as the one already in use ("Europe").
* **Custom Label** and **Description** work as in Override Option Labels. A description shows as a second line in the list and is searched too.
* Group names are plain text and, like custom labels, are not translated per language.
* Icons and groups stay saved if you change the display type. The Visual Picker shows the same icons. Icon Buttons ignore them and keep one icon for every value.

## Display types on dependent picklists

Every picklist display type now works on a dependent picklist: Advanced Picklist, Radio, Radio Buttons, Separated Buttons, Icon Buttons, Survey Buttons, Path Buttons and Visual Picker on a single picklist, and Multiselect Checkbox, Multiselect Checkbox (w/ Select All), Multiselect Badge, Combobox and Visual Picker on a multiselect picklist. Picklist Override Settings now shows on a field with a controlling field, and each type shows only the values for the controlling value chosen.

When the controlling value changes, the form clears a dependent answer the new value does not allow, so the save is never refused for a mismatched pair. An answer the new value also allows is kept, a multiselect keeps only its allowed answers, and the clear carries on to a field that depends on the cleared one. A record that opens with a mismatched pair already in it, saved or prefilled, has the disallowed answer cleared as the form loads.

The values a dependent answer is checked against follow the record's record type first, then the controlling value: the same values its list shows. Each form uses its own record's record type (else the object's default record type for the user, else the master values), so two forms on one page with different record types, or rows of a Table or Repeater with different record types, never clear each other's answers. When the record type changes on the form, the form checks the dependent answers again once that record type's values arrive.

A saved answer whose value has since been made inactive (so the record type no longer offers it) is kept when the record opens. It is cleared only when someone changes its controlling field.

## Signature Pad

{% embed url="https://vimeo.com/891254284" %}

Convert a **Rich Text** field into a drawable signature pad for collecting e-signatures.

![Signature pad configuration toggle](../.gitbook/assets/signature-pad-config.png)

![Signature pad on a form](../.gitbook/assets/signature-pad.png)

### Configuration

1. Create a **Rich Text** field on the object (e.g., label it "E-Signature").
2. Add the field to your form in Form Builder.
3. Open the field customization > **Rich Text Override Settings**.
4. Toggle on **Signature Pad**.

### How It Works

* Users draw their signature directly on the pad.
* On save, the signature is stored as an **image file** inside the rich text field.
* The signature is visible on Salesforce record page layouts.
* External document generation tools can access the image from the rich text field.
* You can toggle between Signature Pad and Rich Text display modes without losing data.

## Tips & Considerations

* **All overrides are purely visual**: the underlying Salesforce field type and data format don't change. A boolean displayed as "Yes/No" radio buttons still stores `true`/`false`.
* **Signature pad requires a Rich Text field**: this is not available on other field types.
* **Phone masking is enabled by default**: turn it off explicitly if you don't want auto-formatting.
* **Rating selectors work with any picklist**: the number of icons matches the number of picklist values automatically.
* **Radios, radio buttons and path buttons adapt to a narrow form**: when the form is 480 pixels wide or less (a phone, or a narrow column or window on a computer), radios stack one to a row, radio buttons wrap onto more rows when they do not fit, and path buttons, which cannot wrap, become a dropdown. Each still shows only the choices you set on the form, in your order and with your custom labels. The form measures its own width, so this works the same on Aura sites, LWR sites and Lightning pages, and it follows the form as it is resized.

## Related Pages

* [Input Field Configuration](input-field-configuration.md): field configuration overview
* [Field Validation](field-validation.md): min/max, regex, required rules
* [Field Labels & Help Text](field-labels-help-text.md): label customization
* [Conditional Logic](conditional-logic.md): show/hide/require/disable rules
