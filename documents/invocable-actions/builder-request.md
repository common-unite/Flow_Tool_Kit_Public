# Builder Request

> One action that builds and reads Flow Tool Kit forms: create a new Form Template or record Form Component, deploy a metadata form, set up an object for forms, list the reusable components, read a template, or read the fields of the objects a form uses. Made for Claude chat through the Salesforce connector; it is not meant for Flow.

## Flow Tool Kit: Builder Request

**Action Label**: Flow Tool Kit: Builder Request
**Category**: Flow Tool Kit: Builder

The Form Builder (Administrator) and Form Builder (Manager) permission sets give access to the action. Each call names an **operation** and passes its inputs as one JSON object. Every request runs as the running user (their object, field and record access), and each request is all or nothing: a refused or failed request saves nothing and returns the reason, while the other requests in the same call still run. One call takes at most 10 requests, and stops starting saves once it has used 60% of its CPU time or 80% of its queries (see [Limits](#limits)).

The action only creates new templates and components. It never changes or deletes an existing Form Template, Form Component or Form Object; make changes in Form Builder or on the record. The one exception is `deployMetadataForm`, which deploys a metadata form the way Form Builder's Save does: a design named for a form that exists updates that form.

### Inputs

| Property | Type | Required | Description |
|---|---|---|---|
| `operation` | String | Yes | `ensureFormObject`, `createFormComponent`, `createFormTemplate`, `formCatalog`, `getFormTemplate`, `objectSchema` or `deployMetadataForm` |
| `requestJson` | String | Yes | One JSON object with `"schemaVersion": 1` and the operation's inputs (below) |

### Outputs

| Property | Type | Description |
|---|---|---|
| `isSuccess` | Boolean | True when the request ran; false when it was refused or failed, with nothing saved |
| `errorMessage` | String | Why the request was refused or failed, in plain words. Blank on success |
| `resultJson` | String | One JSON object with `"schemaVersion": 1` and what the operation saved or read. On a refusal or failure, `{"schemaVersion": 1, "error": {"code": "..."}}` with one of the [error codes](#error-codes) |

### Error codes

A refused or failed request returns `isSuccess` false, the reason in plain words in `errorMessage`, and a code in `resultJson` that a caller can act on without reading the words. The codes never change.

| Code | Meaning | What to do |
|---|---|---|
| `INVALID_REQUEST` | The request JSON is malformed or breaks a rule (missing input, wrong type, a key the save sets itself, a 16th section) | Fix the request as the message says |
| `UNKNOWN_OPERATION` | The operation is not one of the seven | Use an operation from the list |
| `NOT_FOUND` | An object, field, template or component the request names does not exist, or the user cannot see it; also an object newer than the package's API version, which the message names | Check the name or Id, or the user's access; a newer object cannot be used with this package version |
| `ALREADY_EXISTS` | A component with that API name, or a section or field name inside it, already exists | Choose another API name |
| `NO_PERMISSION` | The user lacks the permission the operation needs | Ask an admin for the permission set the message names |
| `TOO_LARGE` | A value is longer than the field it is saved in, or a component's stored design would pass what a component holds | Split it, as the message says |
| `NOT_RUN` | The request was not started: it was past the 10th, the call had used its CPU or query budget, or a deployMetadataForm was not sent alone or was a second in one transaction | Send it again in another call |
| `FAILED` | Anything else went wrong while saving or reading; nothing was saved | Read the message |

```json
{"schemaVersion": 1, "error": {"code": "TOO_LARGE"}}
```

### Limits

- **Text that will not fit its field is refused before the save.** Every text value a template, page, section or component carries is measured against its field's length (131,072 characters for the long text fields, such as a section's or component's Form Config JSON). The refusal names the template, page and section, or the component, section and field, and gives the size and the limit. A component's stored design is the whole design in one field, so a component too large to store as a whole (about 160 fields or more) is refused the same way, with its size: split it into smaller components.
- **A call stops starting saves once it has used 60% of its CPU time or 80% of its queries.** createFormTemplate, createFormComponent and deployMetadataForm requests after that point come back `NOT_RUN` with "Send the rest in another call"; read requests still run. A save already started always finishes or rolls back on its own, so the budget leaves room for it.

---

## Operations

### ensureFormObject

Sets up an object for forms when the org has no Form Object for it. Returns `exists` and changes nothing when one is already there; otherwise queues the Form Object deployment and returns `queued` with its `deploymentId`. The deployment finishes a few seconds later; wait for it before creating a component on that object.

Returns `skipped`, with a `reason`, and queues nothing for an object Salesforce does not let a Form Object point at: an activity (Task, Event), a setup object (User, Permission Set, Group, Role, the territory objects), a Trialforce object, or an object that is not queryable or customizable or has no Apex triggers or page layouts (Work Type, for one). Build record Form Components on those with `createFormComponent`; a metadata form (`deployMetadataForm`) needs a Form Object, so it cannot use them.

The new Form Object is labelled with the object's label and named after its API name, keeping the `_c` of a custom object: `Account__c` gets `Account_c`, so it never takes the `Account` record's name. A record name cannot hold two underscores in a row, so a namespace's `__` becomes `_`, and a name longer than 40 characters is cut to 40. When the name that gives already belongs to another object's Form Object (`abc__Grant__c` and `abc_Grant__c` both come to `abc_Grant_c`), the request is refused with `ALREADY_EXISTS`, naming that record and its object, and nothing is queued: deploying it would move that record to the new object. Add that object's Form Object by hand in Setup under another name. Existing Form Objects keep their names.

In the [free version](../getting-started/free-version.md), only Account, Contact, Case and Lead can be set up, as in the Form Builder's **More objects...**. Any other object is refused with `NO_PERMISSION` ("<object> Object Is Not Available Within the Free Version") and nothing is queued.

```json
{"schemaVersion": 1, "objectApiName": "Contact"}
```

Needs the Form Builder (Administrator) or Form Builder (Manager) permission set (`NO_PERMISSION` otherwise, checked before anything else), and permission to deploy metadata from Apex. In a test org on a beta package version, also turn on **Deploy Metadata from Non-Certified Package Versions via Apex** in Apex Settings.

### createFormComponent

Creates a new record Form Component from its design (the JSON Form Builder stores in the component's Form Config JSON). Refuses a component whose API name is already taken. Needs the Form Builder (Administrator) or Form Builder (Manager) permission set. Returns `componentId`, `versionId` and `qualifiedApiName`.

```json
{"schemaVersion": 1, "component": { "QualifiedApiName": "Volunteer_Profile", "...": "the component design" }}
```

### createFormTemplate

Creates a new Form Template with exactly the pages and sections sent, in the shape **Export** on a Form Template produces, so any exported template is a working example (field names carry the `FlowToolKit__` prefix, as in an export). No default page or section is added, and the name is kept as sent. A section names a record component by its Id in `Form_Component__c`; a header or footer component may be given as `headerComponentId` and `footerComponentId` inside `template`. Record Ids, owner, origin keys and parent lookups are refused, because the save sets them itself. Values Salesforce sets, such as page and section numbers and formula fields, are ignored, as is any field the running user cannot set, so an export can be sent as it is. A page holds at most 15 sections. Returns the template Id and name, and each page's and section's Id in the order sent.

```json
{"schemaVersion": 1, "template": {"formTemplate": {"Name": "Volunteer Sign Up"}, "formTemplatePages": [{"FlowToolKit__Position__c": 1, "FlowToolKit__Page_Label__c": "About you", "FlowToolKit__Form_Template_Page_Sections__r": {"records": [{"FlowToolKit__Position__c": 1, "FlowToolKit__Form_Component__c": "a0X..."}]}}]}}
```

### formCatalog

Lists the reusable components, record components and the latest version of each metadata component, one page at a time, with each component's design in full. Optional inputs: `objects` (only components on these objects), `changedSince` (only components changed since then), `offset` (0 for the first page), `pageSize` (25 by default, at most 50) and `asOf` (the `serverTime` the first page returned, passed back on every later page of the same run). A page holds up to `pageSize` components, fewer only for very large forms. When there is more, `nextOffset` says where the next page starts.

```json
{"schemaVersion": 1, "objects": ["FlowToolKit__Form_Submission__c"], "offset": 0}
```

### getFormTemplate

Reads one Form Template with every page and section in position order, including hidden, Internal Only and External Only pages. Each section's design comes back only when `includeSectionJson` is true.

```json
{"schemaVersion": 1, "templateId": "a0F...", "includeSectionJson": false}
```

### objectSchema

Reads the fields of the objects given, compactly: for each object its label and active record types, and for each field the user can read its `name`, `label`, `type`, `required`, `length` and, for picklists, its active `picklistValues`. Only the objects passed in come back. An object that does not exist, or that the user cannot read, refuses the request and is named in the message. Each object counts as one entry and each field as one more; a page that holds as much as one request can gives `nextOffset`, and a page that starts part way through an object marks it `continued: true`. Join the pages by object name.

```json
{"schemaVersion": 1, "objects": ["Contact", "FlowToolKit__Form_Submission__c"], "offset": 0}
```

### deployMetadataForm

Deploys one metadata form (a form saved as custom metadata, like one saved in Form Builder with Save as Metadata) from its design, updating the form of that name when it exists and adding a new one when it does not: the form's JSON as Form Builder holds it, with `Label`, the form's object, its sections with their fields, and its conditional logic rules with their conditions. Keys may use the `*__` or `FlowToolKit__` prefix. It saves through the same save Form Builder uses, so the result opens in Form Builder like any other metadata form.

**Update or new form is decided by the design's own `QualifiedApiName`.** When it is the qualified API name of a metadata form in the org (as `qualifiedApiName` in an earlier result gives it, with the namespace prefix where the org has one), the form is **updated**: every name is kept as sent, so the save overwrites that form, its sections, fields, rules and conditions, the way Form Builder's own Save does. Send the whole form, as Form Builder does; a setting left out is saved blank. A piece sent under a new name is added. A piece is removed only when it is sent with `*__Delete__c` set to `true`, as Form Builder sends it; a piece simply left out stays on the form. Every piece needs its `QualifiedApiName` in an update. A Form Builder Administrator may update any form; a Form Builder Manager only a form whose Form Managers list them, in a sandbox too (`NO_PERMISSION` otherwise). A section, field, rule or condition name that belongs to another form is refused with `ALREADY_EXISTS`, because the deploy would move that piece into this form. Two updates of the same form are not locked against each other: the last deploy wins, as with two people saving in Form Builder. After the deploy, Form Builder's save adds the form's next version, and every template that uses the form shows the change. Otherwise it lands as a **new form**: every piece gets a fresh name (the way Form Builder names a clone), so it never overwrites an existing form; `names` in the result maps each name sent to its new name. Themes, labels and translations in the design are not deployed; a theme is kept only as a reference by name. Optional input: `objectApiName`, the form's object when the design does not name it.

Refused before anything is deployed, with the reason: a design with no section or field, a blank `Label` or one longer than 40 characters, an object with no Form Object yet (run `ensureFormObject` first), a Form Object that belongs to another object, and a field or condition that names a field the object lacks or the running user cannot read. Needs the Form Builder (Administrator) or Form Builder (Manager) permission set. Codes: `TOO_LARGE` for a label over 40 characters, `ALREADY_EXISTS` for a piece name another form uses, `NOT_FOUND` for an object with no Form Object, `NO_PERMISSION` without the permission set, `INVALID_REQUEST` for the rest.

Send it **alone, one form per call**: a call that holds it with any other request does not run it, and a second save in the same transaction is refused; both come back `NOT_RUN`. Call the action once for each form.

Returns `queued`, `updated` (`true` for an update, `false` for a new form), the `formName`, its `qualifiedApiName`, the `deploymentId` and the counts of sections, fields, rules and conditions. The deployment finishes a few seconds later; its status can be read by that Id (Setup, Deployment Status, or the `DeployRequest` object), and the form then appears in `formCatalog`. Like a save in Form Builder, it also makes the new form the one Form Builder opens next for the running user, when no other form is chosen.

```json
{"schemaVersion": 1, "form": {"QualifiedApiName": "Volunteer_Intake", "Label": "Volunteer intake", "*__ObjectApiName__c": "Contact", "*__sections__r": [{"QualifiedApiName": "Volunteer_Intake_About", "Label": "About you", "*__position__c": 1, "*__fields__r": [{"QualifiedApiName": "Volunteer_Intake_Email", "Label": "Email", "*__position__c": 1, "*__fieldName__c": "Email"}]}]}}
```

The running user needs permission to deploy metadata from Apex, as for `ensureFormObject`.
