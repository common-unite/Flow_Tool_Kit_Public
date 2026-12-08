# build-template

Builds the approved design as a working draft Form Template in the org.

Run it as `/flow-tool-kit:build-template`, or just describe what you want and Claude picks it.

## What it's for

Turns plan.json into a working draft Form Template, one whole form end to end: the template, its pages and sections, every field with its control and width, every page, section and field rule, the banner and logo, and the form-type settings (Stages, Save Progress, review screen, PDF) from the form-type rules table. A changed plan rebuilds cleanly.

It builds in one of two modes, which Claude picks and states as an assumption you can change:

- **Records mode**, for fast prototyping: the template and its new or extended components are built as records and JSON sections, with no metadata deploy. With a Salesforce connector it is built from claude.ai chat or from Claude Code, after you say yes to a question that names your org. Great for quick design, review and changes. Components the org-catalog review chose to reuse are only referenced, by API name or record, never copied. When the prototype is final, convert-to-metadata turns what it created into metadata.
- **Metadata mode**: metadata components deployed through Claude Code, as before.

## When it's used

After the design, or directly: build this plan, rebuild the template after these changes.

## What you say

- "Build this plan."
- "Rebuild the template after the client's changes."
- "Seed a draft template from plan.json in my sandbox."
- "Add the missing Form Submission fields and rebuild."
- "Compare our templates and tell me which sections should become shared components."

## Inputs

plan.json, the org, and optionally the brand kit's pictures and styles.

## Outputs

- A draft Form Template ready to preview.
- Each component in the shape the plan names: JSON on its section, a record component created in the org, or a metadata component that build-form-component deploys and the build then places by name.
- New Form Submission fields where the plan needs them, so the form saves end to end.
- Choices the form needs and the org's field lacks, offered in the same list as the new fields; from chat, one at a time, each after its own yes. A choice that belongs in a global value set is its own question, in Claude Code: Claude says it updates a global value set used across several fields, names every one of those fields, and asks "Are you sure you want to add this value?". You decide. When it cannot name every field, or the set belongs to a package, it does not offer.
- A round-trip check: it reads the built template back and compares it with the plan.
- A rendered check at the end of every build: it opens the form signed out in a headless browser, compares every question, choice, amount and rule with the design, and reports passed, failed (each difference named) or not verified, with the Preview Form steps to check before you share it.
- The review page, redrawn from the plan that was built, or a line saying it is older than the build.
- Every rule walked both ways in Preview.
- A review pass that compares sections across templates and proposes promote, switch or keep, so only sections that really repeat become shared components, reused in each template that has them. It is a file you mark up.

## How it connects

- **Calls:** [build-form-component](build-form-component.md) for component JSON and every metadata component; [build-flow-section](build-flow-section.md) and [build-custom-lwc](build-custom-lwc.md) for those sections; then [build-email-templates](build-email-templates.md) and finally [new-mapping-flow](new-mapping-flow.md).
- **Called by:** [ftk-start](ftk-start.md).

## Why it's valuable

It knows the package behavior that trips people up: the default page and section a new template creates, section IDs that change on every save, headers hidden by default, package fields carrying the FlowToolKit__ prefix in a subscriber org, and rules that must be built exactly or the build stops. Brand styles go on the form's own template; with your org-wide answer they are added to the org's Form Style defaults only where blank. The form keeps its own heading band, card color, section color and label weight, whatever your org's style defaults are, so it looks as the canvas showed it: the question before the build says so. When a rebuild would change them on a form made earlier, the question names each change, or says it could not be read, and waits for your yes. A rebuild's question also names the texts it empties, and the ones that stay and why; a text that changed since is asked about again.

The question also says whose look the form has (a brand kit, your original, colors of its own or the plugin's own), and that only the org's default logo shows on a form with none. A form that carries a brand kit with no yes for it is not built, and Claude gets the words to ask you.

## Where it runs

Records mode runs in claude.ai chat with a Salesforce connector, or in Claude Code. Chat shows every record first, builds only after a yes that names your org (any org, production included), one record at a time, and compares each one with the design before it sends the next. It says the form is built only when every record matched. A reply before that says first that the form was not compared. A difference is said in plain words, and the reply says which permission sets open your own fields on the form. `plan.json` holds your form from the first record, so the next build updates it. It fills the page and section Flow Tool Kit adds to a new form, and deletes nothing. Metadata mode needs Claude Code, which deploys the metadata components through build-form-component. A flow is yours to build in Flow Builder from the plan chat writes, or Claude Code's; custom LWCs and Apex are a deploy. New fields come first: every field has a home before the form is created. In Claude Code, Claude lists them and asks once before creating them. In chat, it asks where each answer goes: chat creates the field, uses one of Form Submission's generic fields, or waits while you add it by hand or in Claude Code; the access to new fields, and who gets it, are their own questions; when the question names one person, a plain yes, or "yes, assign it to that user", is enough. When your form's logo, banner or tile is not loaded into the org yet, chat says so before anything is built and offers the same ways as brand-kit: Claude in Chrome (when your chat has it), Claude Code, or by hand, with each picture's exact name. The build reads only your org's settings from `flow-tool-kit.json`: a plan for an org the file does not list takes nothing of another org, and Claude warns you. [What works in chat](../getting-started.md#what-works-in-chat) lists what is not from chat yet.

## Walkthrough demo

All names and data below are invented. Read the lines aloud as a video script: your words, then what Claude says and does, then the result.

**You:** The client approved the Maple Clinic plan. Build it in the sandbox.

**Claude:** Building from plan.json. Created the template 'Patient Intake' with 3 pages, 7 sections, 31 fields. Contact Details is placed as your existing metadata component, the consent and the insurance questions stay JSON on their sections as you chose, and the emergency contact block, which the plan places in a section and in a Repeater, is one new record component both reference. Added two Form Submission fields: Insurance Member ID and Consent Date. Put the teal brand styles on this form only, as you chose. Set Save Progress and the review screen.

**Claude:** Round-trip check: I read the template back and it matches the plan on all 31 fields and 4 rules. I walked each rule both ways in Preview: the Member ID shows only for Insured Yes, and the guardian block appears under 18.

**Result.** A draft Form Template you can open in Preview, with the check results in a file. Next Claude adds the confirmation email and the conversion flow.

[Back to all skills](../README.md)
