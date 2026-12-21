# Form Components System
> Save, share, and reuse form configurations as Form Component records, enabling component-based form selection in Flows, Experience Cloud, and record pages.

## Video Walkthroughs

{% embed url="https://vimeo.com/762432694" %}

{% embed url="https://vimeo.com/822081867" %}

## Overview

The Form Components system lets you save form configurations as reusable `Form_Component__c` records. Instead of referencing Form metadata by QualifiedApiName every time, you create a Form Component that packages the form definition, object, theme, and layout settings into a single selectable record.

This is especially useful when:
- Admins need to select forms from a dropdown without knowing metadata API names
- You want to store form JSON configurations in a manageable record
- You need to version form configurations or restrict who can manage them
- Experience Cloud pages need a form selection mechanism outside of Flow

## Key Objects

### Form_Component__c

| Field | Type | Description |
|---|---|---|
| `Label__c` | Text | Display name for the component |
| `QualifiedApiName__c` | Text | Unique API name for referencing the component |
| `ObjectApiName__c` | Text | The SObject API name this form is for |
| `FormConfigJSON__c` | LongTextArea | A JSON copy of the form, rebuilt from the component's section, field and logic records each time it is saved |
| `Form_Object__c` | Text | API name of the Form Object metadata record; blank on a component built on an object that had none, which works the same |
| `Theme__c` | Text | API name of the Form Theme |
| `Active__c` | Checkbox | Whether this component is available for selection |
| `Description__c` | Text | Admin description |
| `CategoryTag__c` | Picklist | Organizational category tag |
| `Form_Managers__c` | LongTextArea | User Ids (semicolon-separated) who can manage this component |
| `type__c` | Picklist | Component type (form, table, etc.) |
| `Version__c` | Number | Version number for tracking changes |
| `VersionId__c` | Text | Version identifier |
| `SystemModstamp__c` | DateTime | Last modification timestamp |
| `prefill__c` | LongTextArea | Prefill configuration |
| `horizontalAlign__c` | Picklist | Horizontal alignment setting |
| `verticalAlign__c` | Picklist | Vertical alignment setting |
| `widthSmall__c` | Number | Small screen width |
| `widthMedium__c` | Number | Medium screen width |
| `widthLarge__c` | Number | Large screen width |

## Configuration Modes

For visual browsing, folder organization, and tag filtering in Form Builder, see [Organize Form Components](../how-to-guides/organize-form-components.md).

Flow Tool Kit components that accept form configurations support three input modes:

### 1. Component Mode
Select a Form Component by its QualifiedApiName from a dropdown. The component's stored JSON configuration is used at runtime.

**Best for**: Admins selecting from pre-built form configurations without touching JSON.

### 2. Custom JSON Mode
Build a form configuration using the visual Form Builder editor. The resulting JSON is stored directly on the component's configuration property.

**Best for**: One-off configurations or when you need a specific form that doesn't warrant a reusable component.

### 3. Record Field Reference Mode
Reference a field on a record that contains the form JSON. This enables truly dynamic form selection: the form to render can change based on the record's field value.

**Best for**: Dynamic scenarios where different records need different forms (e.g., different form configurations per record type or account).

## Key Components

### formComponentSelector
A Lightning component for Record Pages that lets users select a Form Component from a dropdown and store the selection on a record field.

- **Targets**: Record Page
- **Uses**: Apex datasources for dynamic picklist values
- **Supports**: Both form and table component types

### formComponentConfigurator
An internal (not exposed) component used by property editors to provide the component selection or custom JSON configuration UI.

- **Modes**: Component selection or JSON editor
- **Used by**: Experience Cloud property editors and Flow CPEs

### formComponentEditor
A standalone wrapper for the custom JSON mode. Opens the Form Builder in a modal for visual form building.

### formComponentPreviewSelector
A shared child component that renders either a combobox (Component mode) or an editor button (Custom JSON mode).

## How It Works

1. **Create a Form Component**: In Form Builder, design your form and save it as a Form Component, or import one from another org: see [Export and Import Form Components](export-import-form-components.md). A `Form_Component__c` record inserted directly has no section or field records, so it shows nothing until it is opened in Form Builder and saved.
2. **Component stores its parts as records**: A record component keeps its sections, fields, conditional logic and conditions in their own records, and saves a JSON copy of the whole form in `FormConfigJSON__c`
3. **Runtime selection**: When a Flow Form, Data Table, Form Template or Experience Cloud component references the Form Component by its `VersionId__c` (`<API name>_v0`), it builds the form from those records and renders it
4. **Version tracking**: Changes to the Form Component update the version number, providing an audit trail

## Works With

| Component | Integration |
|---|---|
| **Flow Form** | Select a Form Component as the form source (via `formQualifiedApiName` or JSON) |
| **Data Table** | Select a Form Component for table column definitions |
| **Experience Cloud Components** | Property editors use formComponentConfigurator for component selection |
| **Form Builder** | Create and edit Form Components visually |
| **Form Templates** | Template sections can reference Form Components |

## Common Patterns

### 1. Admin-Managed Form Library
Create Form Components for common forms (Quick Edit Account, Full Contact Intake, Order Line Items). Admins select from this library when configuring Flow screens; no metadata API names needed.

### 2. Dynamic Form Per Record Type
Store a Form Component QualifiedApiName on each record type (via a custom field). Use Record Field Reference mode to dynamically render the right form based on the record type.

### 3. Versioned Form Configurations
Use the `Version__c` and `VersionId__c` fields to track changes to form configurations over time. Roll back by restoring a previous JSON version.

## Pre-fill Values

A form component placed on a page can start with values already filled in. In Experience Builder (or the Lightning App Builder), select the form component and click **Assign Pre-fill Values** under **Pre-fill Settings**. In **Assign Record Defaults**, search the field list (it lists the object's fields by label and API name, not the labels on the form) and add each field you want filled.

For a Date or Date/Time field, turn on **Current date** (or **Current date/time**) and the field is filled with the date at the moment the form opens, not the date you picked while setting it up. A box beside it moves the value either way: on a Date field, **Days from today** (30 for a due date a month out, -7 for a cut-off a week back); on a Date/Time field, **Hours from now** (-24 for a day back). Query filters and visibility rules use the same box.

This video walks through adding a date field and turning on Current date:

{% embed url="https://vimeo.com/1242499432" %}

### Where each value comes from

<!-- Walkthrough video: the Vimeo embed goes here once the release copy is published -->

On an Experience Cloud page, each field in **Assign Record Defaults** has a **Value source**:

| Value source | What the field gets | Use it for |
| --- | --- | --- |
| **Fixed value** | The value you enter, the same for everyone | A Case Origin of Web, a default Subject |
| **URL parameter** | The value of a parameter in the page's link. Pick one from the list (`pv1` to `pv9`, the `utm_` parameters and the others a Form Template uses), or choose **Named parameter...** and type your own name | A subject, a campaign or an Id sent in an email link |
| **Page record Id** | The Id of the record the page shows | Setting a lookup to the record the visitor is looking at |

**Page record Id** is offered for lookup and text fields. A value from the link is converted to the field's type (text, number, date, checkbox, record Id) the same way as [URL Parameter Mapping](../form-template-framework/url-parameter-mapping.md#type-coercion); a value that does not fit, or a parameter that is missing from the link, leaves the field blank.

**Example: ask a question about the account on the page.** Place **Form (Dynamic Component)** on the Account page of your site, choose **Case** as its object, and in **Assign Pre-fill Values** set **Account ID** to **Page record Id** and **Case Origin** to the fixed value **Web**. Each question a visitor sends becomes a new Case linked to that account.

### A form on another object's page creates a new record

When the page's record belongs to a different object than the form, the form opens blank and saves a new record. The page's record is used only where you map it. When the page's record is the same object as the form, the form opens that record for editing, as before, and prefill values are not applied.

Things to know:

- Placements saved before this setting existed keep working. Every value they hold is a fixed value.
- Anyone can change the parameters in a link. Map only fields you would let the visitor fill in themselves, and check anything sensitive when the record is saved.
- The form saves with the visitor's own access. To link a record, they need read access to it, the same as if they picked it by hand. A site guest who opens the page of a record that is not shared with guests cannot link it: an Aura site sends the guest to the login page, and an LWR site shows the form with "Unknown record" in the lookup and refuses the save with an access message. For a guest form, share those records with the site's guest user, read only.
- On an LWR site, publish the site after changing a placement.

## Site guests and record components

A guest on an Experience Cloud site sees no Form Component records until you share them, because external users see no records by default and Form Components are owned by your internal users. A record Form Component (a name ending in `_v0`, `_v1` and so on) is read as a record wherever it appears: in a section, in a Repeater or Table, and as a Form Template's **Header** or **Footer**. Components built in the Form Builder as metadata (`Form__mdt`) are not records, so they need nothing.

Share them with one guest user sharing rule per site: in **Setup → Sharing Settings**, under **Form Component Sharing Rules**, click **New**, choose **Guest user access, based on criteria**, set the criteria to **Active equals True**, share with the site's guest user, and set **Read Only**. This is [step 5 of the Guest Forms Quickstart](../how-to-guides/guest-forms-quickstart.md#5-share-the-records-guests-need).

Without the rule, the part of the form that uses the component shows a **Form Load Error**: "Form component Household_Member_Row_v0 could not be read. Share the Form Component object with this user. For site guests, add a guest sharing rule on Form Component where Active equals True (Guest Forms Quickstart, step 5)." The rest of the form still loads. The same message shows for a signed-in site member or an internal user who cannot read the component.

Form Components hold the form's design (sections, questions, rules and styles), never anyone's answers. Answers are saved on Form Submission, which stays out of this rule.

## Moving Components Between Orgs

A record Form Component has **Export** and **Import Form Component** buttons, like a Form Template. See [Export and Import Form Components](export-import-form-components.md).

## Tips & Considerations

- **Form Components are SObject Records**: Unlike Form metadata (CMTs), Form Components are regular custom object records. They count toward data storage and are subject to CRUD/FLS permissions.
- **Edit Override**: The `Form_Component__c` object has an edit action override that opens the Form Builder directly, providing a seamless editing experience.
- **Mode Preservation**: When switching between Component and Custom JSON modes in a property editor, the JSON configuration is preserved; switching modes doesn't lose your work.
- **Active Flag**: Deactivate Form Components to hide them from selection picklists without deleting the record. This is useful for retiring old configurations. A deactivated record component that a form still uses no longer reaches site guests, because the guest sharing rule shares only active components.
- **Search and Reports**: Because Form Components are regular records, you can build reports, list views, and dashboards to manage your form library.
