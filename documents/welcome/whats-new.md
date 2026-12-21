# What's New

> The latest features and improvements in Flow Tool Kit.

## Latest Release: v5.10

{% hint style="info" %}
**Install or upgrade:** get the latest release from the [Common-Unite install page](https://install.common-unite.com/products).
{% endhint %}

**New features**

- **Pre-fill a site form from the page's link or record**: each field in **Assign Pre-fill Values** can take a fixed value, a URL parameter or the page's record Id, so one form works on many pages. A form on another object's page now creates a new record.
- **Advanced Picklist**: a searchable picklist with icons and groups for long lists such as countries, and every display type now works on a dependent picklist.
- **Site Design Blocks**: a new **Text** type shows long text as paragraphs, an accordion or tabs; a **Heading** type gives a section a simple title; **Heading Level** (H1, H2, H3) is on every block with a title; and picking the block's **Object** gives every rich text box **Insert Field**, lookups included.
- **Record Card colours**: the badge, tags, progress bar, countdown, strip, band, avatar and the Date Tile's badge top can each take their own colour.
- **Flow Tool Kit: Builder Request** builds and reads forms in one call for Claude chat, and can deploy a metadata form.
- **Page numbers in the Form Template header and footer**, and four catalog templates now sign with a printed name, the date and a signature.
- **Form Builder option windows open in seconds** on long picklists.

**Bug fixes**

- **Form Templates keep every answer**: a field another section still shows keeps its answer when a rule hides one copy, a submission with a blank Unique Id (one your own flow or Apex created) now gets one so no value is lost, hiding a page with a Flow section no longer clears answers from other pages, and dependent picklists follow each record's own record type.
- **Form Builder opens when a Form Object points at a newer Salesforce object**, such as a Grantmaking object: one such Form Object no longer stops Form Builder loading for the whole org.
- **Form (Dynamic) keeps working as a visitor moves around a site**: no more "Oops! No object assigned" in a site header, and a form on the page's own record follows the record. An answer typed and sent at once is saved.
- **Dependent picklists clear an answer the new controlling value does not allow**, so Salesforce no longer refuses the save.
- **Repeaters and Tables**: a reopened submission keeps every row, Save Progress holds large drafts, rows are checked before submit, a row typed just before a save is kept, and a saved Yes/No "No" stays.
- **Site guests**: repeater rows keep what they type, a form with a hidden address section submits, and record form messages show on LWR sites.
- **Forms keep what people type**: hiding a field in one component clears it in both, Enter no longer wipes a form, names stay filled, and a Table's New form survives a resize.
- **Plain messages when a form cannot load**, including a Repeater, section, Table or Dynamic Repeater that cannot read its Form Component.
- **Also fixed**: Record Card button colour overrides, File Upload custom labels, joined button bars, Form Banner Image URL, the prefill window's close button, and the NPC extension setup using the Nonprofit Cloud flows.

**Documentation updates**

- **Merge value formats**: a new walkthrough and fuller documentation of every format.
- **Form Flow User can save the same submission again**, and **what to share with site guests for record Form Components**: both pages now tell admins what to expect and what to set up.

See the [5.10 release notes](../release-notes/release-5.10.md) for every new feature and fix.

## v5.8

**New features**

- **50 realistic starter templates in Explore Templates**: complete forms for events, volunteers, applications, surveys, support, sales and staff, each written for a made-up organization with its own colors, banner photo and records made on submit.
- **Explore Templates gets photo cards, tags and a preview of every question**, and **Use Template** makes a complete, active form of your own in one click, with its confirmation email and, where the template needs one, its Campaign.
- **Import a template by pasting its JSON**, and Form Builder Managers can now use Explore Templates.
- **Convert to Metadata** turns a section's custom design straight into a metadata form, runs with the converting person's own access, and shows a clear finish.
- **Profile and Role rules work for site visitors**: both read as Guest.
- **Likert matrix answers print in the Form PDFs**, and **choice cards fit their text**.

**Bug fixes**

- **Forms, rules and setup screens recover from a dropped network request**, and picklist choices load even when the network blips.
- **Form PDFs**: formatting prints instead of HTML tags, table and repeater rows print their own rich text, and answers print the way the form shows them.
- **Phones**: Repeater rows and Table forms fit the screen, and the Repeater Add button keeps its label.
- **Forms made with Use Template stay linked to their Form Components**, and Form Template Export keeps every page.
- **Also fixed**: Dynamic Repeater Card Spacing on site pages, banner spacing on a site, the 0 to 10 Net Promoter Score with typed scores, Spring '26 Application Form fields, and saving a renamed or copied Form Component.

See the [5.8 release notes](../release-notes/release-5.8.md) for every new feature and fix.

## v5.7

**New features**

- **Limit the record types a form offers, from the Form Builder**: a Record Type question's Included and Excluded lists now hold the object's record types, in a Flow screen, on a New or Edit override and on a Form Template.

**Bug fixes**

- **The record type picked on New now reaches the form**: a form that replaces the New button lists the user's record types, starts on the one picked, and runs rules on Record Type from the start.
- **A Form Component set to Review stays in the Form Builder's list** and opens for editing.

See the [5.7 release notes](../release-notes/release-5.7.md) for every new feature and fix.

## v5.6

**New features**

- **Choose a Repeater or Table section's Edit Form from a list** in the Form Builder, instead of typing the form's API name.

**Bug fixes**

- **A resume link brings back every Repeater and Table row**: before, the section showed one blank row, or none.
- **Repeater and table rows belong to whoever owns the submission**, a queue included.
- **Surveys on record Form Components** save their Likert Matrix total and report their answers.
- **Table and Repeater sections match their preview**: Tables keep to their Min and Max, and show New, Edit and Clone only when their Edit Form is set.
- **Rules**: the Continue button follows page rules on the page you are on, and a question with a show rule follows it inside a Survey Section.
- **Fields**: Integer fields take numbers above 9, an address with no Country part shows its fields, and forms offer every gender and race choice.
- **Form Builder**: it tells you when a Field Format will not work, and a Form Component opened by its name saves.
- **Cache**: Form Templates cache every form, whatever its name, and an edited style sheet shows at once.

See the [5.6 release notes](../release-notes/release-5.6.md) for every new feature and fix.

## v5.5

**New features**

- **Attestation checks line up with the statement**: centred beside a one-line statement, and level with the first line when the statement wraps.
- **A docs page for the Conversion Setup action**, the one read each conversion step starts with.

**Bug fixes**

- **On a phone, radio questions keep your form's choices**: radios stack, radio buttons wrap, and only the choices you set on the form show. Before, a phone could list every value of the picklist field.
- **Repeater and table rows from guest and embedded forms convert on the first pass**, and rows now fill their mapped fields.
- **A conversion that cannot reset its submission now says so**, with an Error row.
- **Review Screen**: a section with errors stays readable on every host.
- **The installer resets the whole Flow Tool Kit cache** after an install or upgrade.

See the [5.5 release notes](../release-notes/release-5.5.md) for every new feature and fix.

## v5.4

**New features**

- **Email fields check for a complete address** (a name, an @ and a domain with a dot) before the form moves on, with [ready-made patterns](../form-configuration/field-validation.md#built-in-email-address-check) to paste into a Field Format.
- **Banner**: one shared header with each template's own logo and colors, plus an org default logo.
- **Help links** (What's New, Slack Support, Office Hours) in the Form and Table Builder.

**Bug fixes**

- **Review screen**: dates show as saved in any time zone, and File Upload fields list their files by name.
- **Installs in orgs without Orders**: Flow Tool Kit no longer stops with "orders aren't enabled" (every version from 4.42.0.3 through 5.3.0.2).
- **A flow's sheet shows only the flow's own buttons**, with no extra Close under them.
- **Add to Account** links the Contact to the converted Account, and **converted Opportunities** are named from the submission's Subject.
- **15-character Ids in email links** reach the prefill flow as 18-character Ids.

See the [5.4 release notes](../release-notes/release-5.4.md) for every new feature and fix.

## v5.3

- **Typing keeps every character**: in Form Templates with a page or section conditional rule (from 5.0 on), a pause mid-word could drop characters or empty the field. Every character now stays, on every host. Forms without those rules never had the problem.
- **Save Progress email**: on ordinary (non-stages) forms, respondents get an email with a link that reopens their draft when they save.
- **PDF on the confirmation email**: attach a PDF of the answers to the confirmation email.
- **Picklist option descriptions**: a short description under each picklist option, set in the Form Builder.
- **Header Tags and a Banner header** for every new Form Template.
- **Export and import Form Components** between orgs.
- **Reprocess many submissions at once**, with a summary before anything changes.
- **Open Web Form** on Form Templates, and a link can now fill in a Time field.

See the [5.3 release notes](../release-notes/release-5.3.md) for the upgrade checklist and every fix.

## v4.1

99 ready-made Form Submission fields (132 to 231) so new forms need zero field creation: generic question shapes, rating-scale batteries sized for instant Likert sections, nonprofit staples, and demographics, all with full value sets and permission set coverage. Plus a thirteen-component grant application demo, the guest first-save fix, and record forms working on objects without MRU. See the [4.1 release notes](../release-notes/release-4.1.md).

## The 4.0 Milestone

Flow Tool Kit 4.0 marks a major milestone: forty-six releases of new capability rolled into one recommended version. The [4.0 release notes](../release-notes/release-4.0.md) collate everything shipped since 3.196, led by eight spotlight features:

- **Stages Mode**: long forms as a non-linear stage overview with statuses, time estimates, collaborative progress records, and a [live public demo](https://common-unite.my.site.com/s/form-template/a0fRQ000003mUy9/affordable-housing-land-trust-application?language=en_US)
- **Save & Resume + Autosave**: silent draft saves plus single-use emailed resume links
- **The Survey Suite**: Likert Matrix sections, Survey Buttons, and Visual Picker cards
- **Number inputs, grown up**: steppers, sliders, and preset amount chips
- **Iframe Embed Mode**: any form on any website, with reCAPTCHA and auto-resizing
- **Prefill Flow + Guest Save Override**: extend prefill, validation, and guest saves with Flow, not code
- **Form Template Sources**: one template powering hundreds of campaigns, events, or programs
- **Per-Template Style Sheets**: scoped CSS per template with an upgrade-safe starter

{% hint style="info" %}
See the [full 4.0 release notes](../release-notes/release-4.0.md) for every new feature, improvement, and fix since 3.196.
{% endhint %}

### v3.241 highlights

Key highlights from recent releases:

- **Number display types** (v3.241): number, currency, and percent fields as a Stepper (minus/plus with a configurable increment), a Slider, or Preset Amount chips with an optional custom-value input, currency and percent formatting intact in every mode
- **Dynamic selector display types** (v3.241): fields named for icons, email templates, image assets, or style sheets get real pickers, including the complete current SLDS icon set
- **Form template save-flow fix** (v3.241): the packaged save flow now ships active; form template saves for standard and guest users work out of the box; if your users hit save errors on templates, this fix alone is worth the upgrade
- **Text fields as text areas + read-only clamp** (v3.241): any Text field can render multi-line, and Maximum Height clamps long read-only content into a scrollable box
- **Likert Matrix sections** (v3.240): survey-style question grids with a shared answer scale, two modes (Picklist and scored Number), a live total row, and optional stamping of the running score into a number field
- **Survey Buttons + Visual Picker display types** (v3.240): picklists as full-width option cards or icon/image cards with brand-tinted selection

## Previous Releases

| Version | Highlights |
|---------|-----------|
| [v5.10](../release-notes/release-5.10.md) | Pre-fill a site form from the link or page record, Advanced Picklist, Site Design Block Text and Heading types with Heading Level and Insert Field, Record Card colours, Form (Dynamic) on every site page, Builder Request for Claude chat, page numbers in the header and footer, dependent picklists clear stale answers, Repeater and Table rows kept and checked, site guest fixes |
| [v5.8](../release-notes/release-5.8.md) | 50 realistic starter templates, Explore Templates photo cards and one-click Use Template, import a template from JSON, Convert to Metadata straight from a custom design, Profile and Role rules for site visitors, Likert answers and cleaner Form PDFs, Repeater and Table forms fit a phone |
| [v5.7](../release-notes/release-5.7.md) | Limit the record types a form offers from the Form Builder, the record type picked on New reaches the form, Review Form Components stay in the builder's list |
| [v5.6](../release-notes/release-5.6.md) | Edit Form picker for Repeater and Table sections, resume links bring back every row, rows belong to the submission's owner, record component surveys save their total and answers, Table Min and Max |
| [v5.5](../release-notes/release-5.5.md) | Radio questions keep the form's choices on a phone, repeater and table rows convert on the first pass and fill their mapped fields, attestation check alignment, installer resets the whole cache |
| [v5.4](../release-notes/release-5.4.md) | Email address check, Banner logo and colors from the template, help links in the builders, review screen dates and uploads, installs without Orders |
| [v5.3](../release-notes/release-5.3.md) | Typing keeps every character, Save Progress email, PDF on the confirmation email, picklist option descriptions, Header Tags, Form Component export and import |
| [v4.0](../release-notes/release-4.0.md) | Cumulative milestone release: Stages Mode, Save & Resume, Survey Suite, number inputs, iframe embed, prefill flow, template sources, style sheets |
| [v3.241](../release-notes/release-3.241.md) | Number display types, dynamic selectors, save-flow fix, section overlap fix |
| [v3.240](../release-notes/release-3.240.md) | Likert Matrix sections, Survey Buttons, Visual Picker |
| [v3.239](../release-notes/release-3.239.md) | Critical flow-save fix, autosave, option labels, style sheets, stage indicators |
| [v3.238](../release-notes/release-3.238.md) | Upgrade-safe (unrestricted) config picklists |
| [v3.237](../release-notes/release-3.237.md) | JSON page-section save fixes, cross-org paste field skip |
| [v3.236](../release-notes/release-3.236.md) | Form Template import fix, style-injection hooks |
| [v3.235](../release-notes/release-3.235.md) | Page Sections Configurator epic |
| [v3.234](../release-notes/release-3.234.md) | Page-sections foundation |
| [v3.211](../release-notes/release-3.211.md) | Formula recalculation, conditional logic improvements |
| [v3.208](../release-notes/release-3.208.md) | Earlier feature release |

## Stay Updated

- **Install**: the [Common-Unite install page](https://install.common-unite.com/products) always has the latest release
- **Slack**: [join the Flow Tool Kit community](https://common-unite.my.site.com/slack) and ask questions there
- **Office hours**: [book a spot in our daily office hours](https://calendly.com/common-unite/daily-office-hours)
- **Vimeo**: [Flow Tool Kit Video Library](https://vimeo.com/showcase/flowtoolkit) for video walkthroughs of new features
- **LinkedIn**: Follow [@flowgrammer](https://www.linkedin.com/in/flowgrammer/) for feature announcements and tips
- **AppExchange**: [Flow Tool Kit listing](https://appexchange.salesforce.com/appxListingDetail?listingId=a0N4V00000HC4zCUAT)
