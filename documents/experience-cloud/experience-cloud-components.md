# Experience Cloud Components

> Lightning Data Service-powered components for displaying and editing records on Experience Cloud pages, using Flow Tool Kit forms without requiring a Flow.

## Overview

Form (Dynamic Component) brings Flow Tool Kit's form rendering to Experience Cloud pages without requiring a Screen Flow. It uses Lightning Data Service (LDS) to read and write record data directly, and displays forms using the same Form metadata you build in Form Builder.

This component is designed specifically for Experience Cloud sites where you need record display or editing capabilities on community pages. Unlike the Dynamic Flow Display (which embeds a full Flow), Dynamic Component renders a form directly on the page with LDS handling all data operations, making it lighter, faster, and more tightly integrated with the page context.

## Where to Use It

* **Experience Cloud** (Community Page and Default): this is an Experience Cloud-only component

## Video Walkthroughs

{% embed url="https://vimeo.com/894319528" %}

{% embed url="https://vimeo.com/998220973" %}

## Quick Start

![Flowless component on an Experience Cloud page](../.gitbook/assets/flowless-form-on-record-page.png)

1. **Build a Form**: In Form Builder, create a Form for the object you want to display/edit.
2. **Add to Experience Cloud Page**: In Experience Builder, drag "Form (Dynamic Component)" onto your page.
3. **Configure via Property Editor**: The custom property editor opens automatically. Select your object, form, and display options.
4. **Set Record Context**: The component automatically binds to `{!recordId}` and `{!objectApiName}` from the page context.
5. **Publish**: Publish your Experience Cloud site.

![Experience Builder with Form component](../.gitbook/assets/flowless-experience-builder.png)

## Properties

### Inputs

| Property        | Type   | Description                                                         |
| --------------- | ------ | ------------------------------------------------------------------- |
| `properties`    | String | JSON configuration string managed by the property editor            |
| `recordId`      | String | Record Id from the page context (default: `{!recordId}`)            |
| `objectApiName` | String | Object API Name from the page context (default: `{!objectApiName}`) |

### Property Editor Configuration

The property editor provides a visual interface for configuring:

| Setting            | Description                                                                          |
| ------------------ | ------------------------------------------------------------------------------------ |
| **Object**         | The SObject API name for the form                                                    |
| **Form Selection** | Choose a Form Component or custom JSON form definition                               |
| **Display Type**   | How to render: `component` (inline), `modal` (dialog), or `button` (click to launch) |
| **Button Label**   | Label text when display type is `button`                                             |
| **Modal Size**     | Dialog width when using modal display: small, medium, large, full                    |
| **Read Only**      | Display the form in read-only mode                                                   |
| **Theme**          | Form Theme for styling                                                               |
| **Hide Success Messages** | Unchecked by default, under **Confirmation Settings**. Check it to stop the success message that pops up after a record is created or saved, for example when your confirmation message or the page you send people to already tells them it worked. Error and validation messages always show. These messages show on Aura and LWR sites alike; before this release, a form placed inline on an LWR page showed none. |

This video checks **Hide Success Messages** on a form in Experience Builder, publishes, then saves on the live page: no message on that form, while a form left at the default still shows it:

{% embed url="https://vimeo.com/1244993314" %}

### Card Style

When **Display Type** is `component`, the **Card** section of the property editor has a **Card Style** setting, so a form on a colored site section can look like the cards of the Site Design Blocks next to it:

| Card Style        | Look                                                    |
| ----------------- | ------------------------------------------------------- |
| **Clean**         | The default: no background, border or shadow, as before |
| **Simple Border** | A white card with a thin border                         |
| **Elevated**      | A white card with a soft drop shadow                    |
| **Flat Fill**     | A soft brand tint with no border                        |
| **Ghost Outline** | A dashed outline on a see-through card                  |

The styles are the Site Design Blocks' own, so they follow your site's design tokens (radius, shadow, card background) the way the blocks do. A form's card stays still under the pointer; only the blocks' cards lift or change on hover.

The **Border** (color, opacity, width), **Radius** and **Background** settings below still apply on top of the style and win over it: pick **Elevated**, then set a border color and a radius to make the card your own. Use **Side Padding** and **Vertical Padding** to give the inputs room inside the card. A form placed before this setting existed reads as **Clean** and looks exactly as it did. On a dark section, Simple Border and Ghost Outline draw a light line that can be hard to see; set a border color there.

### Custom Form on Any Object

**Form (Dynamic Component)** and **Form (Dynamic Repeater)** can show a Custom form on an object that has no [Form Object record](../form-configuration/custom-metadata-types.md#form_object__mdt-allowed-objects) yet, with no trip to Setup.

1. In Experience Builder, select the component and set **Form Selection Mode** to **Custom**.
2. Open the **Object** list and choose **More objects...**, at the top.
3. Type at least two letters of the object's name or API name, then click the object. It is selected straight away.
4. Build the form as usual and publish the site.

The object's Form Object record is added in the background, the same way the [Form Builder's More objects](../screen-components/form-builder.md#create-a-component-on-any-object) does; the form does not wait for it. An object Salesforce does not let a Form Object point at, such as Task or Work Type, gets no Form Object record; the form works the same. **More objects...** shows only in Custom mode, for people who can save in the Form Builder (the **Form Builder (Administrator)** or **Form Builder (Manager)** permission set, with Salesforce's **Modify Metadata** permission), and lists only objects you can read and create. In the [free version](../getting-started/free-version.md) it lists only Account, Contact, Case and Lead.

### Outputs

This component has no Flow outputs (it operates via LDS, not Flow).

## How It Works

**Lightning Data Service**: Unlike Flow Form (which operates within Flow context), Dynamic Component uses LDS wire adapters (`getRecord`, `getObjectInfo`) to read record data and `updateRecord`/`createRecord` for writes. This means:

* No Apex is needed for record CRUD
* Data is cached and shared across components on the page
* Changes are automatically reflected in other LDS-aware components

**Property Editor Pattern**: The component uses the Experience Cloud custom property editor pattern:

1. A wrapper component exposes a single `properties` String property with an `editor` attribute pointing to the property editor LWC
2. The property editor provides a rich admin UI for configuration
3. All settings are serialized as JSON and stored in the `properties` string
4. At runtime, the wrapper parses the JSON and passes individual properties to the core rendering component

**Display Types**: Like Dynamic Flow, the component supports three display modes:

* **Component**: Inline form on the page
* **Modal**: Form in a dialog
* **Button**: Button that opens the form in a modal when clicked

In a modal, the form's save button (its **Button Label**, such as **Send**) sits in the modal's footer beside **Close**, so there is one row of buttons. On the page, it stays at the end of the form.

After a save, the form shows its **Confirmation Message**. With no message and **Auto Navigate** off, it shows a check mark titled **Success** instead. **Form (Component)** placed straight on a page does the same.

## Works With

| Component                  | Integration                                          |
| -------------------------- | ---------------------------------------------------- |
| **Form Builder**           | Uses Form metadata for field/section definitions     |
| **Themes**                 | Styled by Form Theme metadata                        |
| **Form Components**        | Can reference reusable Form Component configurations |
| **Lightning Data Service** | All record operations via LDS (no Apex, no Flow)     |

## Common Patterns

### 1. Record Detail Page Enhancement

Replace the standard record detail component on an Experience Cloud record page with Dynamic Component using a custom form. This gives you full control over which fields appear, their layout, and styling.

### 2. Quick Edit Button

Set `displayType=button` with a label like "Edit Details". Users click to open a styled form in a modal, make changes, and save, all via LDS without a page reload.

### 3. Read-Only Summary

Enable read-only mode to display a formatted, themed summary of record data. Useful for public-facing profile pages or read-only detail views.

## Tips & Considerations

* **Experience Cloud Only**: This component targets Experience Cloud pages exclusively. For Lightning App/Record/Home pages, use Flow Form in a Flow or Dynamic Flow Display.
* **LDS vs Flow**: Because Dynamic Component uses LDS instead of Flow, you don't get Flow logic (decisions, loops, assignments). If you need Flow capabilities, use Dynamic Flow Display instead.
* **Automatic Context**: `recordId` and `objectApiName` are automatically bound from the page context. You typically don't need to set these manually.
* **No Apex Needed**: LDS handles all data operations. This is simpler to set up but means you can't run custom Apex logic during save. For complex save operations, use a Flow-based approach instead.
* **RelaxedCSP**: The component declares `lightningCommunity__RelaxedCSP` capability for proper styling and functionality in Experience Cloud.
* **Form Configuration Modes**: The property editor supports both Form Component selection (metadata reference) and custom JSON form definitions, the same modes available in Form Builder.

## Survey Mode

For the upcoming survey release, enable **Survey Mode** in the **Form (Dynamic Component)** property editor. See the [inline and modal recordings](../form-template-framework/survey-mode.md#enable-it-in-experience-cloud) for question advancement, multi-select **Next**, and modal **Close** behavior.
