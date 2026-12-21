# Form Builder

> The visual WYSIWYG editor for creating and managing form component metadata, the design-time companion to Flow Form and Data Table.

## Overview

Form Builder is the administrative tool where you create, edit, and organize the form component metadata that powers Flow Form and Data Table at runtime. It provides a drag-and-drop interface for defining sections, fields, conditional logic, and styling, all without writing code.

Think of Form Builder as the design surface and Flow Form as the runtime engine. You build your form component layout in Form Builder, and Flow Form renders it as an interactive form for end users. Every form component, section, field, conditional logic rule, theme, and label metadata record can be created and managed through this single interface.

Form Builder is available as a Lightning Tab and can also be embedded on Record Pages for context-specific form component management.

## Where to Use It

* **Lightning Tab** (primary): access via the "Form Builder" tab in your app
* **Record Page**: embed on a record page for context-specific form component editing

## Video Walkthrough

{% embed url="https://vimeo.com/732620945" %}

The redesigned Sections tree and the Live Editor, where fields are edited, moved, resized and removed straight on the preview:

{% embed url="https://vimeo.com/1228428000" %}

## Quick Start

![Form Builder interface with field assignment panel](../.gitbook/assets/form-builder-field-assignment.png)

1. **Navigate to Form Builder**: Open the Form Builder tab from your Lightning app navigation.
2. **Create a New Form Component**: Click "New Form", select an object (e.g., Account), and give your form component a name.
3. **Add Sections**: Click "Add Section" to create logical groupings for your fields.
4. **Add Fields**: Drag fields from the available field list into your sections, or click to add them.
5. **Configure Field Properties**: Click any field to set properties like label overrides, default values, help text, required, read-only, and conditional visibility.
6. **Save**: Save your form component. It's now available to select in Flow Form and Data Table components.

## Key Features

### Create a Component on Any Object

<!-- Walkthrough: the Vimeo embed goes here once the release copy is published -->

1. On the **Form Components** tab, click **New** and choose **Record Component**. The Form Builder opens.
2. Open the object list and choose **More objects...**, at the top.
3. Type at least two letters of the object's name or API name, then click the object.
4. Click **New** and build the form as usual. You can save and use it right away.

The first time an object is picked, the Form Builder also adds its [Form Object record](../form-configuration/custom-metadata-types.md#form_object__mdt-allowed-objects) in the background, so the object is in the list for everyone afterwards. You do not have to wait for it.

Some objects can never have a Form Object record, because Salesforce does not let custom metadata point at them: activities such as Task and Event, setup objects such as User, and objects without Apex triggers or page layouts, such as Work Type. You can still build record Form Components on them. The Form Builder adds no Form Object record for them, so you find them again under **More objects...** each time you start a new component on them.

**More objects...** shows for people with the **Form Builder (Administrator)** or **Form Builder (Manager)** permission set and Salesforce's **Modify Metadata** permission, which both sets include. It lists only objects you can read and create. Salesforce cannot show a form on a few of them, such as Solution and Idea; the search tells you when you pick one. Forms saved as metadata, on the Form Builder tab, need the Form Object record first, so that list starts with **Add New Object** instead.

On a Flow screen, the form picker lists every object that has a Form Object record. Pick one with no forms yet to create its first form there.

In the [free version](../getting-started/free-version.md), the object list for a record Form Component or a custom JSON form offers only Account, Contact, Case and Lead, and so does **More objects...**; a component already on another object keeps it. The same search is in the Custom form of **Form (Dynamic Component)** and **Form (Dynamic Repeater)** on Experience Cloud sites: see [Custom Form on Any Object](../experience-cloud/experience-cloud-components.md#custom-form-on-any-object).

### Find and Organize Form Components

Click **Select Form Component** in the toolbar to browse form previews. Use the folder tree, **Category**, **Tags**, or the name and description search to narrow the list. Hover over a card or focus it with the keyboard to read its details, then select it to open the form.

In **Settings → Folder and Tags**, assign the current form to a folder and add reusable tags. See [Organize Form Components](../how-to-guides/organize-form-components.md) for animated walkthroughs of tagging, creating folders, and filtering previews.

### Section Management

* Create, reorder, and delete sections within a form component
* Set section labels, descriptions, and display options
* Configure section-level conditional visibility
* Choose between standard layout and accordion display

### Choose an Image for a Section

1. Add or select an **Image** section and open its **Image** tab.
2. Under **Asset Name**, click **Select Image**, or **Change Image** when an image is already selected.
3. Browse the image folders, or search by label, description, or API name.
4. Click an image tile to apply it. The selected image fills the editor's available width, with **Image Override Field** below it.
5. Click **Save** to keep the section changes.

Use **Change Image** to replace the asset or **Remove** to clear the selection.

![Selecting an Image section asset, browsing image folders, and changing the selected image](../.gitbook/assets/873-image-section-selector-demo.gif)

### Field Configuration

* Add any field from the selected object
* Override field labels, help text, and placeholder text
* Set fields as required, read-only, or hidden
* Configure default values and validation rules
* Set field order within sections via drag-and-drop

### Change a Field

Point a question at a different field without removing it and setting it up again. Click **Change Field** beside the merge field button: on the field editor toolbar, in the Form Component Outline, in the Customize Section Fields list, or on the hover bar over a field in the preview. Search for the new field and click **Change Field**.

{% embed url="https://vimeo.com/1242104876" %}

- Every setting is kept unless it is not valid for the new field: labels, help text, widths, position, conditional rule, prompts, required and read-only always stay. A setting that belongs to another data type resets, and the window lists what will reset before you confirm.
- Only fields not already in the section are offered, grouped by data type.
- Not offered for address parts, Likert rows and Table Builder columns. Conditional rule conditions and merge fields that name the old field are not rewritten.

### Preview Forms in Flow Builder

You can preview how your form will look directly within Flow Builder; no need to run the entire flow.

![Preview form in Flow Builder](../.gitbook/assets/preview-form-in-flow-builder.png)

### Conditional Logic

* Define show/hide rules based on field values
* Support for AND/OR logic combinations
* Preview conditional behavior within the builder

### Global Styles

Use the **Global Styles** tab (under **More** when space is limited) to set the org defaults: the look every form starts from. **Basics** sets the overall appearance; **Advanced** fine-tunes one detail at a time without replacing Basics. The selected form component only provides the preview. While this tab is open, the bar at the bottom of the page shows **Reset org defaults**, **Cancel** and **Save org defaults** in place of the form's own buttons, and saving stores the org defaults, not the form component.

This tab needs the **Form Builder (Administrator)** permission set, and saving also needs **Customize Application**. To change one Form Template only, use the **Style Editor** tab on that template's record instead. See [Form Styles: Org Defaults and Template Overrides](../form-configuration/form-styles.md) for a quick start, where saved styles apply, how the layers combine and how to move styles between orgs. Developers can use the [CSS token reference](../form-configuration/style-token-reference.md).

### Theme Assignment

* Assign a theme to control visual styling
* Preview theme colors and fonts in real-time

### Form Labels (Translations)

* Create and manage translatable labels for field text
* Support for multiple languages

### Table Mode

* Configure form components for use with Data Table
* Set column-specific properties like width, sorting, and calculations

## How It Works

**Metadata Architecture**: Form Builder creates and manages Custom Metadata Type (CMT) records:

* **Form\_\_mdt**: The top-level form component definition (object, name, theme, settings)
* **Form\_Section\_\_mdt**: Sections within a form component (order, label, visibility)
* **Form\_Field\_\_mdt**: Individual fields within a section (field API name, label overrides, validation, order)
* **Form\_Conditional\_Logic\_\_mdt**: Visibility rules for sections and fields

When you save in Form Builder, it writes these CMT records. When Flow Form renders, it reads them.

**JSON Export/Import**: Form Builder can export a form component's entire configuration as a JSON string. This JSON can be:

* Stored in a text field or Flow variable for dynamic form rendering
* Used with the `formJSON` property on Flow Form and Data Table
* Shared between environments without deploying metadata

## Works With

| Component           | Integration                                                            |
| ------------------- | ---------------------------------------------------------------------- |
| **Flow Form**       | Renders the form components you build here                             |
| **Data Table**      | Uses form component metadata for column definitions and inline editing |
| **Form Templates**  | Template pages reference form components built here                    |
| **Themes**          | Themes created in Form Builder apply to form components and tables     |
| **Labels**          | Translation labels managed here appear on rendered forms               |
| **Form Components** | Saved configurations are stored as reusable form components            |

## Common Patterns

### 1. Build a Simple Input Form Component

Create a form component for Contact with a "Basic Info" section containing First Name, Last Name, Email, and Phone. Set Email as required. Save and use in Flow Form.

### 2. Create a Multi-Section Application

Build an intake form component with sections like "Personal Information", "Employment History", and "References". Use conditional logic to show the References section only when a checkbox is checked.

### 3. Design a Table Layout

Create a table component in table mode for Opportunity Line Items. Configure columns with appropriate widths and add a SUM calculation on the Amount field. Use with Data Table.

## Tips & Considerations

* **Naming Convention**: Use descriptive names for your form components (e.g., "Account\_Quick\_Edit" or "Contact\_Full\_Intake"); these names appear in the Flow Form property editor.
* **Field Order Matters**: The field order you set in Form Builder is the order they render at runtime. Drag to reorder.
* **JSON vs Metadata**: Metadata-based form components deploy with your package/change set. JSON-based form components are stored as strings and are more portable but harder to version control.
* **Permissions**: Form Builder requires appropriate permissions to create/edit Custom Metadata Types. Ensure admins have the necessary access.
* **Performance**: Form components with 50+ fields work fine but take slightly longer to load in the builder. Consider splitting into multiple sections.
* **Cross-Object**: Each form component is tied to a single object. For multi-object screens, create separate form components for each object.
