# Prefill Flow

The **Prefill Flow** lets you run an autolaunched Flow when a Form Template first loads, populating fields and seeding repeater/table sections with logic you control, no Apex required. The Flow runs server-side, queries any records the running user can see, and returns a Form Submission that becomes the form's starting state.

This replaces the older pattern of wrapping `formTemplate` in a Screen Flow just to run a Get Records before render. Drop `formTemplate` directly on an Experience Cloud or Lightning page, point its Form Template at a Prefill Flow, and the form prefills itself.

## When the Prefill Flow runs

The Flow runs exactly once, on the **initial load of a fresh Form Submission** (no Id yet). On resumed drafts (an existing Form Submission re-loaded by Id), the Flow does **not** run; the draft's persisted values are the source of truth on that path.

While the Flow runs, the template shows a loading placeholder in place of its pages. The pages mount once the Flow has finished and its outputs are in the submission, so a respondent never sees a half-ready form behind the modal. A Flow with a screen shows that screen in the modal; a Flow with no screen shows the modal's spinner until it finishes. Only the Flow can close the modal: it shows no close X and Escape does not close it, so give every screen a way to finish, such as its Next or Finish button.

## Configuring a Form Template

1. Open the Form Template record.
2. In the **Default Form Values** section, set the **Prefill Flow** picklist to the API name of the autolaunched Flow you want to run. The base package ships with `(Form) Prefill | Template` (the starter) and `Bypass` (the default: no prefill flow runs).
3. Save.

Every page or component bound to this Form Template inherits the prefill behavior. You don't configure it per-placement.

![Prefill Flow picklist on the Form Template edit modal](https://raw.githubusercontent.com/common-unite/Flow_Tool_Kit_Public/main/documents/screenshots/123-prefill-flow-demo.gif)

## The Flow contract

Your prefill Flow must accept one input variable and return at least one output variable. Two optional outputs let you seed related records or stop form load entirely.

| Variable | Direction | Type | Required | Purpose |
| --- | --- | --- | --- | --- |
| `record` | Input | SObject `Form_Submission__c` | Yes | The Form Submission after **every** prefill layer has been applied (see [What `record` contains](#what-record-contains) below), so your Flow can read existing values and decide whether to keep, overwrite, or fall back. |
| `prefillRecord` | Output | SObject `Form_Submission__c` | Optional | Merged field-by-field over the local Form Submission: fields you set win, fields you leave out keep their existing value. Missing or null is a silent bypass; the form renders with whatever was already prefilled. Setting `Id` means the row already exists (your Flow inserted or found it): the form updates that record on every save instead of inserting a new one, which is how the resume path returns a saved draft. |
| `prefillRelatedRecords` | Output | Collection of SObject `Form_Submission__c` | Optional | Seeds repeater or table sections. Each entry's `Internal_SectionId__c` tells the form which section it belongs to (see [Section Tag routing](#section-tag-routing) below). |
| `hasError` | Output | Boolean | Optional (default false) | When `true`, the form stops loading and the error illustration shows instead. Use this to gate form load on conditions only your Flow knows about. |
| `errorMessage` | Output | String (rich text supported) | Optional | When `hasError = true`, this string renders as the illustration subtitle. Supports HTML formatting and Flow merge fields. |

## What `record` contains

Your Flow runs **last**, after every other prefill layer. By the time `record` reaches you it already holds, weakest first:

| # | Layer | Applies to |
| --- | --- | --- |
| 1 | **Prefill Values** JSON, **or** the **Prefill Template** record, **or** record-create defaults (whichever is configured; they are mutually exclusive, and all three are skipped when Skip Prefill is on) | New submissions |
| 2 | Framework stamps: Status, Form Template, Unique Id, Form Start Date Time | New submissions |
| 3 | Source Id and the source lookup field, when the form was reached through a [source record](form-template-sources.md) | New submissions |
| 4 | **Source prefill mappings** from the Form Template Source config | New submissions |
| 5 | **[URL parameter mappings](url-parameter-mapping.md)** | New submissions, non-Flow only |
| 6 | **Source live mappings**, which re-stamp on every load | New **and** resumed |

Because you run last, you can see and override anything above. Because the output is merged rather than substituted, you only have to set what you actually want to change.

> On a resumed draft none of this happens: the Prefill Flow does not run at all, and the saved values plus live mappings are the source of truth. Once an applicant has started a form, their prefill is locked.

## How `prefillRecord` is merged

The form merges your output **by field presence, not by value**:

* A field you set on `prefillRecord` replaces the existing value.
* A field you leave alone keeps whatever layers 1 to 6 put there.
* A field you set to **blank or null still counts as set**, and will clear the existing value.

That last point is the one that catches people out. "Not setting a field" and "setting a field to null" are different things, and only the first one is safe.

### The Get Records trap

Assigning a **queried record** straight to `prefillRecord` is the usual way admins hit this:

```
Get Records → Contact_Submission
Assignment  → prefillRecord = Contact_Submission     ← every queried field, nulls included
```

A queried record carries **every field in the query**, and any field that is empty in the database arrives as null. Merging that wipes the URL parameters, source mappings and Prefill Template values the form had already seeded.

Use a Transform (below) that maps only the fields you own, or seed `prefillRecord` from `record` first and then modify it, so untouched fields keep their prefilled values.

## The starter flows are examples, not the only way

Both starter flows are worked examples. They show one way to fill the form, and you are free to build yours differently. They map fields in two styles, so you can see each:

| Style | How it maps | Where to see it |
| --- | --- | --- |
| **Transform elements** | Each output field is mapped by hand in the flow | The Pre-fill Mappings defaults in both starters |
| **Prefill From Mapped Record action** | Fields copy through the sections mapped on their form components (Form Template Mapping tab), so the flow carries no field list | The Prefill (Account), Prefill (Primary Contact) and Prefill (Alternate Contacts) steps in both starters |

You do not need a Transform when your sections are mapped. Keep one when you want default values or fields that are always set, whatever the sections map.

## The Prefill From Mapped Record action

This walkthrough shows the starter flow's three Prefill steps, then a form opening already filled from an Account and its Contacts.

{% embed url="https://vimeo.com/1241917566" %}

**Form Submission | Prefill From Mapped Record** copies record values onto the submission through the Submission Field Maps of the template's sections. A value on the record replaces the submission value; a blank value never clears one. It has three modes:

| Mode | You pass | It does |
| --- | --- | --- |
| **Single** (default) | The submission and one record your flow fetched (an Account, a Contact, a Program) | Copies the record through every section mapped to its object. Pick the Form Submission lookup the record stands for (for example Account or Parent Account) so two records of one object use their own sections. Chain one call per record and pass each call's Form Submission output to the next. Works for guest users, because the flow fetches the record. |
| **Related** | The submission, a collection of records, and a Section Tag | Turns each record into one row for the repeater or table section with that tag, through that section's map. Assign the action's Related Records output to `prefillRelatedRecords`. |
| **Auto** | The submission, with its lookups (Account, Contact 1 and so on) already set | For users who may read the source records (internal users, permissioned Experience Cloud users). Each section map that names a lookup queries that record as the running user, reading only fields the user can see, and copies its mapped fields. Related rows still need Related mode. |

Pass the **Form Template Id** (the flow input `record.Form_Template__c`) when the submission you hand the action was built by a Transform: a Transform output carries only the fields it maps, so the action cannot find the template from it. Both starters do this. When the template is unknown the action copies nothing and says so in Skipped Mappings.

**Strip Null Values** (since 5.3) leaves empty fields out of the submission and rows the action returns; formula, auto-number and other read-only values stay, because the form displays them. Turn it on for the call whose output becomes `prefillRecord` or `prefillRelatedRecords`: the form holds that record and sends it back on every save, so an empty field only makes each save bigger. With Strip Null Values on and no Source Record, the action only strips. The starters use that on the resume path: Get Records returns the saved submission with every field, most of them empty, and **Prefill (Saved Submission)** strips it before it becomes `prefillRecord`.

The starters fetch all fields in their Get Records steps, so a field you map on a form component later is copied without editing the flow. If your clone lists fields instead, include every mapped field in the Get Records step for Single and Related; fields that are not on the record are skipped and listed in the action's Skipped Mappings output.

## Surgical mapping via Transform

The starter `(Form) Prefill | Template` uses **Transform elements** for field mapping. Each `transformValueActions` entry maps one output field, so the Transform's result includes only the fields your Flow owns. This avoids the most common mistake: bulk-copying every field of `record` onto `prefillRecord`, which would wipe out the Form Template's prefill values and any URL parameters the running user passed in.

The starter Flow:

1. Looks up the running user's Contact (matches by `$User.ContactId`, the Form Submission's `Contact_1__c`, or the Form Submission's `Account__c` via OR logic).
2. Looks up the Contact's Account.
3. A **Switch** decision guards downstream work, only proceeding when both Contact and Account exist (so anonymous guests with no Contact safely no-op).
4. The **Pre-fill Mappings** Transform builds `prefillRecord` with `Contact1_First_Name__c`, `Contact1_Last_Name__c`, `Contact1_Phone__c`, `Contact1_Email__c`, plus Account fields (`Company__c`, `Company_Phone__c`, `Website__c`, `Description__c`).
5. The Transform result is assigned to `prefillRecord` as defaults, then the Prefill From Mapped Record action runs three times: **Prefill (Account)** and **Prefill (Primary Contact)** in Single mode, and **Prefill (Alternate Contacts)** in Related mode with the tag `Contacts`. Each action writes its output straight to `prefillRecord` or `prefillRelatedRecords`.

![Starter Flow canvas in Flow Builder](https://raw.githubusercontent.com/common-unite/Flow_Tool_Kit_Public/main/documents/screenshots/123-prefill-flow-builder-canvas.png)

## Section Tag routing

`prefillRelatedRecords` needs to know which repeater or table section each record belongs to. Sections have a runtime `Form_Template_Page_Section__c.Id` that changes every time the template is copied or migrated, a bad value to hard-code in a Flow.

**Use Section Tags instead.** Each Form Page Section has a new **Section Tag** picklist field. Pick a stable identifier like `Contacts`, `Tasks`, `Cases`, or `Opportunities` (or add your own value to the `Data_Conversion_Tag_s` global value set).

On each entry in `prefillRelatedRecords`, set `Internal_SectionId__c` to the tag value (e.g. `"Contacts"`). The form normalizes at runtime:

- Matches a section's `Form_Template_Page_Section__c.Id` → kept as-is
- Matches a section's `Section_Tag__c` → swapped for the runtime Id
- No match → field cleared, record dropped from render, console warning logged

A trigger enforces Section Tag uniqueness within a Form Template, so you can't accidentally tag two sections the same way.

## Preventing form load (the `Already_Submitted` pattern)

When your Flow detects a condition that should block the user from filling out the form, set `hasError = true` and `errorMessage`. The starter Flow ships this pattern active for the duplicate-submission case:

1. After Contact + Account lookups, the Flow queries `Previous_Form_Submission`: Form Submissions matching this Contact, this Form Template, and submitted status.
2. The Switch decision adds an `Already_Submitted` rule: when `Previous_Form_Submission IsNull = false`, route to an Assignment that sets `hasError = true` and `errorMessage` to a rich-text template referencing `{!Contact.FirstName}`, `{!Previous_Form_Submission.Form_Template__r.Name}`, and `{!Previous_Form_Submission.Submission_Date__c}`.
3. The form replaces itself with the error illustration showing the personalized message.

Extend this pattern for any condition: license checks, eligibility windows, application-status gates. Each new rule routes to its own Assignment element that sets `hasError + errorMessage` before terminating.

## Two starter flows ship: pick autolaunched or screen

As of v3.231 the package ships **two** starter prefill flows with identical underlying logic. Admins pick which API name to put in `Form_Template__c.Prefill_Flow_Api_Name__c`:

| Starter | Type | When to use |
| --- | --- | --- |
| `Form_Submission_Prefill` | Autolaunched | Default. Runs server-side with no UI. The formTemplate LWC's `formTemplateFlowModal` hosts it; for autolaunched flows the modal stays hidden behind the spinner state and closes once outputs return. Zero UX cost. |
| `Form_Prefill_w_Screen_Template` | Screen Flow | Same logic as the autolaunched starter, plus **sample screens** demonstrating where admins can plug in user validation inputs and custom error messages. Use when you want to display screens before the form template renders: intro/welcome screens, terms-of-service acceptance, custom validation prompts, etc. **If the user bypasses or clicks through the screens to finish, the form loads normally**; screens only block the form load if an admin's clone explicitly sets `hasError=true` and the configured error message. |

Both starter flows expose the same input (`record`: Form_Submission) and output variables (`prefillRecord`, `prefillRelatedRecords`, `stages`, `hasError`, `errorMessage`), so swapping between them on a given Form Template requires no LWC or controller changes.

## Cloning the starter to customize

Both starter Flows are shipped as **Template flows** (`isTemplate=true`); you'll see a Clone affordance in Setup → Flows. To customize:

1. Open the starter Flow in Flow Builder (pick the autolaunched or screen-flow starter depending on whether you want UI screens).
2. Click **Save As** → **A New Flow** to clone into your namespace.
3. Edit your clone (Contact lookup, Transforms, error gating, screens; all yours).
4. Activate the clone.
5. Add your clone's API name to the `Form_Template__c.Prefill_Flow_Api_Name__c` picklist values via Setup → Object Manager → Form Template → Fields & Relationships → Prefill Flow → New Picklist Value.
6. Point your Form Template at the clone.

## Surgical assignment vs. bulk copy

**Do not** drop a Transform that maps every field of `record` onto `prefillRecord`. This is the most common admin mistake. Any field present on `prefillRecord` overwrites the corresponding field on the live Form Submission, including the ones the Form Template's own prefill record and URL parameter mappings already set. Bulk copying wipes those out.

Instead: each Transform element should map only the fields your Flow is responsible for computing. Leave every other field untouched on `prefillRecord` so the existing prefill values flow through unchanged.

If you want a field set conditionally (*"use the Contact's email if we have one, otherwise keep whatever was already prefilled"*), use a formula resource with `BLANKVALUE`:

```
BLANKVALUE({!Contact.Email}, {!record.Contact1_Email__c})
```

Map the formula to the Transform's output instead of the raw `{!Contact.Email}` reference.

## URL parameter security

URL parameters on a guest community page are public and tamperable. Don't carry sensitive identifiers (Salesforce record Ids, email addresses, etc.) in the URL where someone can guess or modify them.

**Recommended pattern when you must carry an identifier in a URL:** add a custom Text field on the source object (e.g. `Contact.Prefill_Token__c`, length 22, External Id, Case-sensitive, Unique). Populate it via a record-triggered Flow on insert. Merge the field into your email templates (`{!Contact.Prefill_Token__c}`). Your prefill Flow's Get Records filter matches by the token field instead of by Id.

A 22-character base-62 random token has ~131 bits of entropy, non-enumerable and non-guessable for any practical attacker. No encryption, no HMAC, no shared secret to manage, no expiration logic.

What this pattern doesn't protect: leaked URLs (forwarded emails, screenshots). Rotate the token field on the affected record to invalidate the old link.

## Guest users and the upsert override

When a guest user fills out a form on a guest community, they can INSERT a new Form Submission (Salesforce allows that), but they cannot UPDATE one in user mode (Salesforce sharing blocks it). An insert is refused too when the record points at something the guest cannot read, for example an Account or Contact stamped by a URL parameter or a prefill flow. The **`Form_Submission_Upsert`** Flow exists as the documented escape hatch. It ships on the default run mode; since 5.3 the form starts it from Apex, where the default runs in system context (see [How the form starts the save flow](#how-the-form-starts-the-save-flow)).

From 4.46 a refused save is no longer silent: the flow returns the fault and the form shows it, with the raw platform message and the remedy. Before 4.46 the submission save's fault path ended the interview cleanly and the respondent saw "Submitted successfully" with no record. **A clone made before 4.46 keeps that wiring**, because Save As copies the elements as they were: open your clone, select the **Upsert** element that saves the Form Submission, and point its fault path at **Assign Error Message**, or clone the packaged flow again.

The Flow defines the *interface*; your override decides how it runs. Since 5.3 the packaged flow, started from Apex on the default setting, runs in system context; override it in User Context, Enforces User Permissions to keep each respondent's own access, or in System Context for guests who must update their saved submissions.

To enable guest-user updates:

1. Clone `Form_Submission_Upsert` into your own namespace.
2. Set your clone's Run In Mode to `System Mode Without Sharing` (or a more constrained scope you can defend).
3. Save it as a flow override of the packaged flow (Flow Builder's **Save as flow override**), so every save runs your clone without anything pointing at it; see [Overriding Packaged Flows](../advanced-topics/overriding-packaged-flows.md), including what to check when the override is deployed with metadata.
4. Document the security review: keep `without sharing` to the smallest scope, validate the inbound `record` shape and ownership before persisting, log anything unexpected.

Salesforce and the Flow Tool Kit managed package are NOT responsible for data exposure or destructive DML introduced by a subscriber override. The override mechanism gives you full control over the DML; the security review is on you.

### How the form starts the save flow

**Since 5.3 the form starts `Form_Submission_Upsert` from Apex** (`FormTemplate_Controller.saveFormSubmission`). Before 5.3 it rendered a hidden Flow component (`lightning-flow`) that started the flow in the browser. The flow, its inputs, its outputs and every override are unchanged; only the way the form starts it changed.

**The bug that forced the switch (#1039).** On an LWR site the Flow component starts a flow with a request that carries every input in the **address (URL)**, not in the request body. The save hands the whole submission to the flow as its `record` input, so the address grows with the answers. Past about 17,000 characters the site refuses the request before any flow runs: **HTTP 414 URI Too Long** or **431 Request Header Fields Too Large**. Nothing is saved, nothing is logged, and the respondent sees "Hmm, that didn't work. Check your internet connection and refresh the page", which blames their connection.

It hit two ways:

| How | What filled the address |
| --- | --- |
| A resumed application (REDF, 2026-11-06) | The prefill flow returned the saved submission with all 566 Form Submission fields, 471 of them empty. Every one rode the next save: a 29,031-character address, refused with 414. |
| A long fresh application | Answers adding up to about 16,000 to 19,000 characters. Real text fails sooner: a space or most punctuation takes 3 address characters, an accented letter 6 to 9. |

Measured on an LWR site in a scratch org, as the site guest, saving one answer of the given length:

| Answer length | Before 5.3 (Flow component) | Since 5.3 (Apex) |
| --- | --- | --- |
| 4,000 | address 5,042 characters, reached the server | address 145 characters, body 4,734, reached the flow |
| 16,000 | address 17,042, reached the server | not measured |
| 19,000 | address 20,042, refused (431) | not measured |
| 24,000 | address 25,042, refused (414) | address 145, body 24,734, reached the flow |
| 100,000 | address 101,042, refused (431) | address 145, body 100,734, reached the flow |

The test form's text boxes hold 40 characters, so at these lengths the flow then refused the value itself ("data value too large"): the point is that the request now reaches it. An Apex call that is not cacheable sends its parameters in the request body, so the save reaches the flow at any length; the only limit left is each field's own length. A 30,000-character answer in a long text field saves whole (Apex test `FormSubmissionSave_Utility_Test`).

**Why the save flow's run mode now matters.** A flow started from Apex does not inherit the user's access the way a flow started in the browser does: in **Default Mode** ("User or system context, depends on how the flow is launched") it runs in system context. Salesforce added a fix in Winter '27 (API 68.0): **User Context, Enforces User Permissions**, which keeps the running user's own access whoever starts the flow. So:

| The flow that runs | How it runs when the form saves |
| --- | --- |
| The packaged `Form_Submission_Upsert` (no override) | **Default**, so **system context**. Before 5.3 the browser start gave it the respondent's access. |
| Your override, **System Context** | System context, as you chose. Unchanged. |
| Your override, **User Context, Enforces User Permissions** (API 68 or later) | The respondent's own access. |
| Your override, **Default** (any override saved before 5.3) | **System context**, the same as the packaged flow. |

The form applies no security of its own: the flow that runs decides what may be saved. **To keep saves to each respondent's own access, override the save flow (or open your existing override), save it as API version 68.0 or later, and set How to Run the Flow to User Context, Enforces User Permissions.** Choose System Context only if guests must update their saved submissions.

Smaller resumed records: the starter prefill flows now return the saved submission through **Prefill From Mapped Record** with **Strip Null Values** on (see [The Prefill From Mapped Record action](#the-prefill-from-mapped-record-action)), so a resumed form receives only the fields that hold a value. Formula values, the submission number and other read-only fields still arrive.

### How a save finds an existing submission

The form gives every new submission a **Unique Id** (`UniqueId__c`, an external Id that must be unique). Until the submission has a record Id, the upsert flow saves it by upserting on that Unique Id, so the same submission sent twice should land on one record. When the save succeeds, the flow returns the record with its Id, the form keeps it, and every later save updates by Id.

Guests always save through this flow. Logged-in users do too when the form is embedded in another website, or when the page has repeater or table rows waiting to be saved; otherwise they save directly.

Whether the upsert finds the existing record depends on who can see it: it only matches records the person saving can read. A guest cannot read a submission after saving it, because Salesforce hands guest-created records to the site's default owner.

| Who saves, through which flow | A save carrying only the Unique Id of an existing submission |
| --- | --- |
| Guest, packaged flow (user mode) | Finds no match, tries to insert a new record, and is refused by the unique Unique Id: the form shows **Save Failed** with `DUPLICATE_VALUE` on Unique Id. Nothing is saved and no duplicate is created. |
| Guest, your override in System Mode Without Sharing | Finds the existing submission, updates it, and returns its record Id. The next save updates by Id. |
| Logged-in site member, packaged flow, who can read and edit the submission (for example its owner) | Finds it, updates it, and returns its record Id. |
| Logged-in site member, packaged flow, who cannot read the submission | Same as a guest on the packaged flow: `DUPLICATE_VALUE`, nothing saved. |
| Logged-in site member, your override, without a permission set granting the override | The save does not start: **Save Failed** says the person does not have permission to run the form's save process. Give the override to the same users who use the form. |

Measured in a scratch org on the 4.46 build: as the site guest, and as a Customer Community Plus user holding Form Flow User plus Edit on Form Submission, both on an embedded form page.

In practice the form sends a submission without its Id only when a save is repeated before the first one reports back. From 4.46 the form runs one save at a time: a second Submit started while a save is running is ignored, whichever way it arrives. A `DUPLICATE_VALUE` on Unique Id therefore means the person saving cannot see their own earlier submission: give guest forms the System Mode Without Sharing override described above.

## Troubleshooting

### "I added a Prefill Flow and now my URL parameters stopped working"

Your Flow is bulk-copying `record` onto `prefillRecord`, which overwrites every field, including the ones URL parameters set. **Fix:** open your Transform elements and remove every `transformValueActions` entry except the fields your Flow is responsible for computing.

### "My prefilled rows in the repeater are wiped out when the user edits"

Your `prefillRelatedRecords` entries don't have a stable identifier the repeater can track. **Fix:** stamp `ExternalId__c` on each entry with a non-empty value (the source Contact Id is a natural choice). The form derives `_Id` from `ExternalId__c` so the repeater can match across re-renders.

### "Prefill Flow Error: flow could not be loaded"

The picklist value points to a Flow that doesn't exist or isn't active. **Fix:** in Setup → Flows, confirm your cloned Flow is named exactly as the picklist value and shows status Active. If you renamed it, update the picklist value to match.

### "Prefill Flow Error: returned an error"

Your Flow's body threw an error during execution. **Fix:** open the browser console while the form loads; the LWC logs `event.detail` from the Flow runtime, which includes the error and the failing element. Cross-check against Setup → Process Automation → Paused and Failed Flow Interviews if needed.

### "Flow finishes but no prefill happens"

`prefillRecord` is missing from the Flow's outputs, OR your Switch/Decision logic isn't reaching the Transform that sets it. This is treated as a silent bypass (not an error); the form renders normally with current values. **Fix:** confirm at least one path through your Flow reaches an Assignment that writes to `prefillRecord`, and that the output variable name is exactly `prefillRecord` (case-sensitive).

### "Guest user can't save the form"

The Form Submission already has an Id and Salesforce sharing blocks the guest UPDATE. The default upsert override Flow runs in user mode and won't bypass this. **Fix:** clone the override Flow into your namespace with elevated sharing as described above, and wire it through the override mechanism.

### "Save Failed: duplicate value found: Unique Id duplicates value on record with id"

A save carried the Unique Id of a submission that already exists, and the person saving cannot see that submission, so the save tried to create it again. Nothing was saved and no duplicate was made. **Fix:** for guests, use the System Mode Without Sharing override, so the save finds the existing submission and updates it. For logged-in users, share the submission with them, or let them save through that override. See [How a save finds an existing submission](#how-a-save-finds-an-existing-submission).

## Security disclaimer

Salesforce and the Flow Tool Kit managed package are NOT responsible for data exposed through misconfigured or intentionally relaxed prefill Flows. The client org is responsible for reviewing every Flow it authors against the data exposure model of the surrounding page (authenticated user, guest user, internal user) and applying appropriate sharing posture (user mode by default, elevation only with deliberate review).
