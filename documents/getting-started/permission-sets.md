# Permission Sets

> Flow Tool Kit includes four permission sets. Assign them based on what each user needs to do.

{% hint style="info" %}
**Prerequisites**: Flow Tool Kit must be installed in your org. See [Installation](installation.md).
{% endhint %}

## Video Walkthrough

{% embed url="https://vimeo.com/756547514" %}

## Overview

![Permission set list in Salesforce Setup](../.gitbook/assets/permission-set-list.png)

| Permission Set           | For                              | Summary                                                                                             |
| ------------------------ | -------------------------------- | --------------------------------------------------------------------------------------------------- |
| **Form Builder Admin**   | System Administrators            | Full access: build forms, manage templates, admin utilities, cache management, metadata operations |
| **Form Builder Manager** | Delegated admins / form builders | Build and manage forms and templates; no admin utilities or setup access                           |
| **Form Builder Internal User** | Internal users who work with form data | View templates, work with every submission and its answers, use Form Analytics; cannot build components or change templates |
| **Form Flow User**       | End users who fill out forms     | Minimum runtime access: render forms, submit data, use invocable actions in flows                  |

{% hint style="info" %}
**A fifth, single-purpose set.** The package also includes **Form Style Defaults Manager**, which only lets a user save the org-wide form style defaults on Form Builder's Global Styles tab. Form Builder Admin already includes that access, so most orgs never assign it on its own.
{% endhint %}

## Form Builder Admin

**Assign to**: System Administrators and users who need full control over Flow Tool Kit.

This is the most permissive set. It grants:

* **83 Apex class accesses**: all runtime, builder, and admin utility classes
* **1,010 field permissions**: full read/edit on all Flow Tool Kit fields
* **17 object permissions**: full CRUD on all Flow Tool Kit objects
* **5 custom tabs**: Form Builder, Form Components, Form Submissions, Form Templates, Table Builder
* **14 Visualforce pages**: CacheFlow (cache management), Form Submission Print and Reprocess, Form Template Clone/Export/Import/Print/Results, Form Component Export/Import
* **User permissions**: Access Content Builder, Modify Metadata, View Roles, View Setup

## Form Builder Manager

**Assign to**: Non-admin users who need to build, edit, and manage forms and templates.

{% hint style="info" %}
**Delegated Admin Pattern**: Form Builder Manager is designed for power users who aren't System Administrators but need to create and manage forms for their teams. They can do everything a form builder needs (create forms, manage templates, configure fields) without requiring admin-level org permissions.
{% endhint %}

This set grants:

* **72 Apex class accesses**: all runtime and builder classes, excluding admin utilities
* **852 field permissions**: read/edit on nearly all Flow Tool Kit fields
* **17 object permissions**: full CRUD on all Flow Tool Kit objects (same as Admin)
* **No custom tabs**: tabs must be assigned separately or via an app
* **The same 14 Visualforce pages as Admin**, including Form Template Clone/Export/Import and Form Component Export/Import
* **No setup permissions**: no View Setup, Modify Metadata, or Content Builder access

Form Builder Manager users can:

* Create, edit, and delete forms in Form Builder
* Configure fields, sections, conditional logic, and themes
* Create and manage Form Templates (multi-page forms)
* Clone, export and import Form Templates, and export and import record Form Components (a Manager updates an existing component only when its Form Managers list them; see [Export and Import Form Components](../form-configuration/export-import-form-components.md))
* Manage Form Submissions (review, convert)
* Use all Invocable Actions in Flows
* Access all Form Tool Kit objects and fields

Form Builder Manager users **cannot**:

* Reset the form cache (the **Reset Form Cache** button in Form Builder, gated on the **Form Component Admin** custom permission)
* Access Salesforce Setup pages
* Modify metadata

## Form Builder Internal User

**Assign to**: internal Salesforce users who review submissions and results but do not build forms.

This set sits one step below Form Builder Manager. It grants every field Manager does, so nothing on a submission is hidden, and leaves out the building.

Form Builder Internal User users can:

* View Form Templates, their pages and their form components
* Create, edit and delete Form Submissions and their answers, and review and reprocess them
* Use Form Analytics in full, including the Campaign filter and the Compare view
* See the Campaign a submission, an answer and a stored result belong to
* Open the Form Analytics, Form Submissions and Form Templates tabs

Form Builder Internal User users **cannot**:

* Create or edit form components (no Form Builder, Table Builder or Form Components tab)
* Create, edit or delete Form Templates, pages or page sections
* Import Form Templates
* Access Salesforce Setup or modify metadata

{% hint style="warning" %}
**Internal users only.** This set grants access to the Campaign object, which some Experience Cloud licenses cannot hold. Do not assign it to portal users or the Guest User. They use Form Flow User.
{% endhint %}

## Form Flow User

**Assign to**: End users who interact with forms in Flows but never build or manage them.

This is the minimum set needed for form rendering at runtime:

* **36 Apex class accesses**: runtime classes only (form rendering, data operations, invocable actions)
* **446 field permissions**: read/edit on fields needed for form submission and interaction
* **11 object permissions**: runtime objects only (excludes Campaign, Form\_Submission\_Conversion\_Log\_\_c, and deployment events)
* **No custom tabs, Visualforce pages, or setup permissions**

Form Flow User grants access to these invocable action classes:

* Collection Subset, Remove Nulls
* DateTime/Epoch conversions
* Duplicate Check, Merge Records
* File Upload handlers
* Get SObject Type, Record Types
* Upsert Bypass Duplicates
* Form Submission Data
* Form Configuration and Repeater Configuration

{% hint style="warning" %}
**Common mistake**: Forgetting to assign Form Flow User to end users. If a user can't see form fields or gets "Insufficient access" errors when filling out a form in a Flow, check their permission set assignment first.
{% endhint %}

### No Campaign Access

Form Flow User is the base set for everyone who fills out a form: internal users, portal users and the Guest User. It holds only access that every license can have. Some Experience Cloud licenses cannot reach the Campaign object, so this set grants no access to Campaign and no access to any field that looks up to a Campaign.

What that means in Form Analytics for a user whose only set is Form Flow User:

* The charts, the numbers and the View report links work, and cover every answer.
* There is no Campaign filter and no Compare view.

To give an internal user the Campaign filter and Compare, assign **Form Builder Internal User**. For a portal user whose license can reach Campaigns, create a permission set in your own org that grants Read on Campaign and on the Campaign fields of Form Submission, Form Submission Answer and Form Template Result, and assign it alongside Form Flow User.

### Create and Read Only on Submission Records

Form Flow User grants **Create and Read, but not Update**, on **Form Submission** and **Form Submission Stage**.

This is deliberate and cannot be changed in the packaged permission set. Form Flow User must stay assignable to the Experience Cloud **Guest User**, and Salesforce does not allow a guest user to hold the Edit or Delete object permission. A permission set that granted Edit could not be assigned to the guest user at all, which would break every public form.

**Saving a draft again does not need Update.** Since 5.3, every explicit save (**Save Progress**, a page change that saves, and **Submit**) runs the save flow, **(Form) Upsert | Overridable**, from Apex. The packaged save flow ships on the default run mode, and a flow started from Apex on the default run mode runs in system context, which does not check object permissions. So a user whose only Flow Tool Kit permission set is Form Flow User, internal or on Experience Cloud, can save a submission, come back and save it again as often as they like. See [How the form starts the save flow](../form-template-framework/prefill-flow.md#how-the-form-starts-the-save-flow).

{% hint style="info" %}
**When a signed-in user who holds only Form Flow User still needs Update**

A few saves still write the record directly, which needs Update:

* **Autosave** of a submission that is already saved. Without Update it is skipped quietly, and the next Save Progress or Submit saves everything.
* **Email me a resume link** on a signed-in form that is not embedded on another website. Without Update the user sees a message that they have no edit access.
* **A user who cannot run the save flow** (for example, an override that their permission sets do not grant). The form then falls back to a direct update.
* **Your own override of the save flow set to User Context, Enforces User Permissions.** It runs with the user's own permissions, so the user needs Update.

**Fix for internal users**: assign **Form Builder Internal User**, which grants full access to submissions.

**Fix for portal users**: create a permission set in your own org that grants **Edit** on `FlowToolKit__Form_Submission__c` and `FlowToolKit__Form_Submission_Stage__c`, then assign it alongside Form Flow User to every user who fills out forms. Field-level access is already granted by Form Flow User, so the two object permissions are all you need to add.

**Do not assign that permission set to the Guest User.** Salesforce blocks the assignment, and guests do not need it.
{% endhint %}

Users holding **Form Builder Admin**, **Form Builder Manager** or **Form Builder Internal User** hold Update on these objects through all three sets, so none of this applies to them.

Record-level access still applies on top of object permissions. **Form Submission** uses a **Private** external sharing model, so a user can update a submission they own. If your process has one person resume a submission that someone else created, add a sharing rule or Apex sharing as well.

## Comparison Matrix

| Capability                     | Admin | Manager | Internal User | Flow User |
| ------------------------------ | :---: | :-----: | :-----------: | :-------: |
| Build forms in Form Builder    |  Yes  |   Yes   |       No      |     No    |
| Fill out forms in Flows        |  Yes  |   Yes   |      Yes      |    Yes    |
| Create a new submission        |  Yes  |   Yes   |      Yes      |    Yes    |
| Update an existing submission  |  Yes  |   Yes   |      Yes      | Through the save flow; autosave needs Edit |
| Manage Form Templates          |  Yes  |   Yes   |   View only   |     No    |
| Review/convert submissions     |  Yes  |   Yes   |      Yes      |     No    |
| Form Analytics                 |  Yes  |   Yes   |      Yes      | No Campaign filter or Compare |
| Campaign access                |  Yes  |   Yes   |      Yes      |     No    |
| Use Invocable Actions in Flows |  Yes  |   Yes   |      Yes      |    Yes    |
| Reset form cache               |  Yes  |    No   |       No      |     No    |
| Import/export templates (VF)   |  Yes  |   Yes   |       -       |     No    |
| Import/export record components |  Yes  | Yes (listed in Form Managers to update) |  -  |     No    |
| View Setup                     |  Yes  |    No   |       No      |     No    |
| Custom tab access              |  Yes  |    No   |       -       |     No    |
| Apex classes                   |   83  |    72   |       -       |     36    |
| Field permissions              | 1,010 |   852   |       -       |    446    |
| Object permissions             |   17  |    17   |       -       |     11    |

## Assignment Best Practices

![Assigning a permission set to a user](../.gitbook/assets/permission-set-assignment.png)

1. **Start with the least privilege**: assign Form Flow User to all users who interact with forms, Form Builder Internal User to internal users who review submissions and results, and Manager only to users who need to build forms.
2. **Use Form Builder Manager for delegated admins**: don't give System Administrator profiles just for form building. Form Builder Manager provides everything a form builder needs.
3. **Audit regularly**: review permission set assignments quarterly to ensure users have the right level of access.
4. **Don't combine with restrictive profiles**: permission sets add to (never subtract from) profile permissions. If a profile restricts object access, the permission set may not be enough.

## Related Pages

* [Installation](installation.md): install the package and assign permissions
* [Core Concepts](core-concepts.md): understand how forms, sections, and fields work
* [FAQ](../faq-troubleshooting/faq.md): common permission-related questions
