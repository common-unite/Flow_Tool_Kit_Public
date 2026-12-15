# URL Parameter Mapping

> Capture values straight from the link: map URL query parameters into Form Submission fields the moment a Form Template loads, no Flow required.

URL Parameter Mapping lets admins configure a Form Template to read values from the page URL and populate them directly onto new Form Submissions. Map UTM tracking codes, referral IDs, pre-filled field values, or any custom parameter, all without wrapping the form in a Flow.

This is especially powerful with [Form Template Sources](form-template-sources.md). When a user clicks a campaign link with tracking parameters, the form loads with the campaign's overrides AND the URL parameters are captured on the submission, giving you full attribution in a single click.

![URL Parameter Mapping Editor](../.gitbook/assets/url-param-mapping-editor.png)

## Use Cases

* **Marketing Attribution**: capture `utm_source`, `utm_campaign`, `utm_medium` on every submission for reporting
* **Referral Tracking**: pass a referral code via `pv1` and map it to a custom field on Form Submission
* **Pre-filled Fields**: include a donor ID or account number in the URL to pre-populate form fields
* **Campaign Linking**: pass a Campaign ID via `pv2` and map it directly to a lookup field
* **A/B Testing**: use `utm_content` to track which link variant drove the submission
* **Payment Flows**: capture `payment_intent` from Stripe redirect URLs

## How It Works

1. Admin opens a Form Template record and clicks the **URL Parameter Mapping** quick action
2. The editor modal opens; select Form Submission fields and map each one to a URL parameter key
3. Save the mappings (stored as JSON on the Form Template record)
4. When a user loads the form via a URL with matching parameters, the values are automatically assigned to the new Form Submission

**Example URL:**

```
https://yoursite.com/form-page?pv1=REF-12345&utm_source=email&utm_campaign=spring-2027
```

With mappings:

* `pv1` → `Referral_Code__c`
* `utm_source` → `UTM_Source__c`
* `utm_campaign` → `UTM_Campaign__c`

The form submission is created with all three fields pre-populated.

## The reserved `sourceId` parameter

`sourceId` is **not** a mapping. It is a reserved parameter the form reads before anything else, and it tells the form which record's [Form Template Source](form-template-sources.md) config to load under:

```
https://yoursite.com/apply?sourceId=701xx0000000ABC
```

Point it at a source record (a Campaign, say) and the form resolves that record's source configuration on the **first** load: the Form Template it nominates, its prefill and live field mappings, its field overrides, the source lookup field, and the `Source Id` stamp on the submission.

### Which spelling to use where

| Where the form lives | Use | Why |
| --- | --- | --- |
| Experience Cloud (LWR or Aura), Visualforce, any standalone page | `?sourceId=` | The parameter survives to the page untouched |
| Lightning app page, Home page, record page | `?c__sourceId=` | **Lightning Experience deletes query parameters that are not namespaced** with `c__`, so a plain `sourceId` never reaches the form |

The form accepts either spelling, so you never have to think about it beyond picking the right one for the surface. The same constraint applies to the mapped parameters below (`pv1`, `utm_source` and so on) on a Lightning page.

> If you paste a link with `?sourceId=` into a Lightning page and nothing happens, look at the address bar. If the parameter has vanished from the URL, Lightning stripped it and you need the `c__` prefix.

* **No setup required.** Unlike the mappings below, `sourceId` needs no entry in the URL Parameter Mapping editor. It works on any placement.
* **It outranks a fixed Form Template.** If the component is configured with a template and the URL supplies a `sourceId`, the source decides the template. The configured template is the fallback for when no `sourceId` is present.
* **A hosting record still wins.** On a record page, the record the form is sitting on takes precedence over the URL.
* **A bad id degrades quietly.** An unrecognised or tampered id falls back to the configured template with no source overrides applied, rather than erroring.
* **Not available in iframe embeds.** The embed page names its Form Template directly, so `sourceId` has no effect there.

> Mapping a parameter to the `Source Id` field through the editor below does **not** do this. That only writes the value onto the submission after the form has already resolved; use the reserved `sourceId` parameter to actually load under a source.

### Rules

* **New submissions only**: URL parameters are only applied when creating a new Form Submission. Resuming a saved submission never overwrites existing values.
* **Non-Flow context only**: when the form runs inside a Flow, use the existing `Form (Get Url Parameters)` screen component instead. URL Parameter Mapping is for forms loaded directly on record pages or Experience Cloud.
* **One param, many fields**: the same URL parameter can be mapped to multiple Form Submission fields (e.g., map `pv1` to both `Referral_Code__c` and `Campaign_Source__c`).
* **Intelligent type coercion**: URL parameters are strings, but the system automatically converts values to match the target field type (numbers, booleans, dates, times, lookups).

### Type Coercion

| Target Field Type         | Conversion               | Example                                    |
| ------------------------- | ------------------------ | ------------------------------------------ |
| Text, Email, URL, Phone   | Direct assignment        | `pv1=hello` → `"hello"`                    |
| Number, Currency, Percent | Parse as decimal         | `pv1=99.95` → `99.95`                      |
| Integer                   | Parse as integer         | `pv1=42` → `42`                            |
| Checkbox                  | `"true"` or `"1"` → true | `pv1=true` → `true`                        |
| Date                      | Parse ISO format         | `pv1=2027-06-01` → `2027-06-01`            |
| DateTime                  | Parse ISO format         | `pv1=2027-06-01T09:00:00Z` → full datetime |
| Time                      | 24-hour `H:mm`, `HH:mm`, `HH:mm:ss` or `HH:mm:ss.SSS`, optional trailing `Z` | `pv1=9:30` → `09:30:00.000Z` (9:30 AM) |
| Lookup (Id)               | 18-character record Id   | `pv1=001xx000003DGbr` → `001xx000003DGbrAAG` |
| Picklist                  | Direct assignment        | `pv1=Option A` → `"Option A"`              |

Invalid values (e.g., `"abc"` for a number field) are silently skipped; the field is left blank rather than causing an error.

For a **Lookup** or **Id** field, a 15-character record Id is turned into its 18-character form before anything else sees it. A Lightning email template's lookup merge field writes the 15-character Id into a link, so a prefill flow would otherwise receive an Id in a form the rest of Salesforce never returns, and a flow step that expects 18 characters can fail. An 18-character Id, and any value that is not a record Id, arrives unchanged. Text, External Id and every other field type are never converted. The reserved `sourceId` parameter is converted the same way.

For a **Time** field, write the time on the 24-hour clock: `9:30`, `09:30`, `14:05`, `09:30:15` and `09:30:15.5` all work, and a trailing `Z` is accepted. Hours run 0 to 23 and minutes and seconds 0 to 59, so `25:00`, `9:75`, `noon` and `9:30 PM` are skipped.

## Admin Setup

### Step 1: Open the URL Parameter Mapping Quick Action

Navigate to a Form Template record and click **URL Parameter Mapping** in the action buttons.

> **Don't see the action?** You may need to add it to the Form Template page layout or Lightning record page. Go to **Setup > Object Manager > Form Template > Page Layouts** and add the "URL Parameter Mapping" action to the layout. For Lightning pages, edit the page in Lightning App Builder and add the action to the highlights panel.

![Quick Action on Form Template](../.gitbook/assets/url-param-mapping-quick-action.png)

### Step 2: Add Field Mappings

In the editor modal:

1. **Select a field** from the dropdown: shows all updateable Form Submission fields (internal/system fields are filtered out)
2. **Choose the URL parameter** from the combobox: select which URL param key populates this field
3. **Repeat** for each field you want to capture
4. Click **Save Mappings**

![Mapping Editor](../.gitbook/assets/url-param-mapping-editor.png)

### Available URL Parameters

| Parameter        | Description                       |
| ---------------- | --------------------------------- |
| `pv1` – `pv9`    | Generic parameters for custom use |
| `utm_source`     | UTM tracking: traffic source      |
| `utm_content`    | UTM tracking: content variant     |
| `utm_medium`     | UTM tracking: marketing medium    |
| `utm_term`       | UTM tracking: search term         |
| `utm_campaign`   | UTM tracking: campaign name       |
| `payment_intent` | Stripe payment intent ID          |
| `eventType`      | Event type identifier             |

### Step 3: Build URLs with Parameters

Construct URLs that include your mapped parameters:

```
https://yoursite.com/form-page?utm_source=linkedin&utm_campaign=spring-drive&pv1=VIP
```

When users click these links, the form loads and the mapped fields are automatically populated.

## Technical Reference

### Storage

Mappings are stored as a JSON array in `URL_Parameter_Mapping__c` (Long Text Area) on `Form_Template__c`:

```json
[
  { "param": "utm_source", "field": "UTM_Source__c" },
  { "param": "utm_campaign", "field": "UTM_Campaign__c" },
  { "param": "pv1", "field": "Referral_Code__c" }
]
```

### Components

| Component                            | Description                                              |
| ------------------------------------ | -------------------------------------------------------- |
| URL Parameter Mapping (Quick Action) | Opens the mapping editor modal on a Form Template record |

### How It Works at Runtime

When the Form Template component loads outside of Flow context:

1. Reads `URL_Parameter_Mapping__c` JSON from the Form Template record
2. Reads URL parameters from the page reference state (or falls back to `location.href` for Experience Cloud)
3. For each mapping, reads the URL parameter value and coerces it to the target field's data type
4. Assigns the value to the Form Submission record before rendering the form
5. Skips any parameters that are missing from the URL or fail type coercion

{% hint style="info" %}
The `pv1` to `pv9` parameters are the same general-purpose parameters used by [iframe embeds](../advanced-topics/iframe-embed.md), so an embedded form and a directly-linked form can share one mapping configuration.
{% endhint %}

## Related Pages

- [Pre-fill Values](../form-configuration/form-components-system.md#pre-fill-values): set fields from the link, or from the page's record, on a form component with no Form Template
- [Form Template Sources](form-template-sources.md): per-source context for reusable templates
- [Prefill Flow](prefill-flow.md): prefill from the running user's data instead of the URL
- [Iframe Embed](../advanced-topics/iframe-embed.md): passing pv1 to pv9 into embedded forms
