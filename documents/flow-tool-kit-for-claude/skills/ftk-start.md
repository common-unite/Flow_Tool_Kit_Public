# ftk-start

The front door: takes a plain request and runs the right skills in the right order.

Run it as `/flow-tool-kit:ftk-start`, or just describe what you want and Claude picks it.

## What it's for

Takes a request in your own words and sends it to the right skills in the right order. You never need to know the other skill names. Examples: "convert this FormAssembly form into a form template", "make these into form components", "turn this into a screen flow", "design a grant application on Outbound Funds".

It also settles the few things only you can answer, once per organization. It does not stop to ask them: it takes a default for each, names the defaults in one line of the plan so you can correct them, and asks only when a step needs the answer:

- Is this org on the **free** or the **paid** Flow Tool Kit edition? This decides whether forms are built on the source object (Contact, Account and so on) with Form Builder field mapping, or directly on Form Submission. The answer is stored with the org catalog and every skill reads it.
- Which **audiences** will use the form: guest (public site), portal (signed-in site users) or internal staff? Access fixes are built per audience.
- Do you want a **brand kit** (colors, fonts and voice pulled from the organization's website)? It is optional. If you already have one in your Claude account, it names it and asks whether this form should use it, and asks which when there are several. With none, it always asks: a website you gave is the kit's starting point, and otherwise it offers to make one from your website (recommended) or go on without one (your original's look, else the default). After an open request's one question, it asks this in the next reply, before drawing.

If the request is open and comes with no form ("can we build a new form template?"), it asks one plain question about how the form will be used, best guess first, before it reads the org. Once you answer, it reads the org, states a short plan and starts. A request for advice ("should this be a repeater or a table?") is answered first, with no org read and no questions before the answer.

Bring a form (a PDF, a Word document, a photo, a FormAssembly or web form) and the first reply asks one thing: should it look like your original (recommended), or be optimised for Flow Tool Kit? It decides the whole design, so it is asked before anything is drawn, once, and not when you already said which. A vague request that comes with a form gets that one question, not two. With a fillable PDF the same message also shows what was read, for you to confirm before any design.

Once the source is read, it drafts the form at once. Anything else the source did not say (the confirmation message, who the emails come from, Save Progress, the logo and banner, who reviews, the program, how it is built) is taken as Claude's recommendation and listed under the draft as an assumption. Correct any of them in a line. It asks only what blocks the build: a section that matches a component your org already has, which kind of org it is (or whether to install the NPSP or Nonprofit Cloud extension) when the form saves people, or a shared component that would change in place. New fields are asked once, when the build starts.

## When it's used

Any time you ask for Flow Tool Kit work in plain words. Claude picks it from the request.

## What you say

- "I need to convert our FormAssembly patient form to Flow Tool Kit."
- "Design a grant application on Outbound Funds."
- "Turn this Google Form into a form template."
- "Start a form project for our volunteer sign-up."
- "Make these three forms share their address and contact blocks."

## Inputs

The request; the source (a FormAssembly export or link, a PDF, a Google Form, an existing Flow or Form Template) or a brief; the org your Claude is connected to.

## Outputs

A short plan of which skills will run and what each produces, then the draft with its assumptions listed for you to correct, then the rest of the work, step by step. It asks only what it cannot find in the org or the source. It keeps these habits: it catalogs the org before it plans so nothing is rebuilt, keeps sections local unless they repeat, shows you the design before anything touches the org, and runs the Flow Section and custom LWC checks.

## How it connects

- **Calls:** [org-catalog](org-catalog.md) (before any plan or design), [form-migrate](form-migrate.md) or brief mode, [formassembly-capture](formassembly-capture.md), [brand-kit](brand-kit.md), [form-design](form-design.md), [build-template](build-template.md), [build-form-component](build-form-component.md), [build-flow-section](build-flow-section.md), [build-custom-lwc](build-custom-lwc.md), [new-mapping-flow](new-mapping-flow.md), [flow-access-fix](flow-access-fix.md), [field-audit](field-audit.md), and the site skills when the request is about a site.
- **Called by:** Nothing. It is the entry point.

## Why it's valuable

You get the Flow Tool Kit method by asking in plain words, and every request lands in the same tested sequence. You never have to remember which skill comes next.

## Where it runs

Claude Code (local or web) and claude.ai chat. It plans and asks; the skills it calls say where they run. In chat with no Salesforce connector on, it says so first and goes on without an org. In chat with the connector on, the whole form is done there, each change after your own yes that names your org: every field has a home before the form is created, and chat asks where an answer goes when the org has no field for it. Only a deploy needs Claude Code.

## Walkthrough demo

All names and data below are invented. Read the lines aloud as a video script: your words, then what Claude says and does, then the result.

**You:** I work with Riverbend Arts Fund. They have a FormAssembly grant application and want it on Flow Tool Kit. Can you start that?

**Claude:** Happy to. One question first, because it decides the whole design: should it look like your original (the FormAssembly form), or be optimised for Flow Tool Kit? A. Look like your original (recommended) B. Optimised for Flow Tool Kit.

**You:** A.

**Claude:** Your original it is. I read your org first. It already has an address block and a contact block as Form Components, so I will reuse those. Here is the plan: read the FormAssembly form, ask you about anything it leaves out, design the form, build the template, add the confirmation email, build the conversion flow that saves answers to Contacts, then fix access for the guest user. I am assuming the paid edition, a public form with staff review, and the form's own colors with no brand kit; tell me if any is wrong. Starting with the form.

**You:** All right, and yes, pull a brand kit from their website.

**Claude:** Brand kit on. I read the form: 3 pages, 26 questions, 4 show and hide rules. Here is the draft on its canvas. I assumed a few things, so just tell me what to change. The confirmation thanks them, says the panel decides by the end of March, as your form does, and goes out from your org's usual sender; no staff notice. Save Progress and a resume link are on, since this is a long application. The logo and banner come from the brand kit. One thing blocks the build: "Contact information" matches your component Contact Details, which lacks Website. I drew it extended with Website. Extend it, reuse it as it is, or build it new?

**You:** Extend it. And the panel decides by mid-April.

**Claude:** Extended, and mid-April it is. The draft is updated.

**Result.** Claude runs the skills in that order and reports after each one. You typed a few short sentences and answered the one question the build needed.

[Back to all skills](../README.md)
