# build-email-templates

Builds the confirmation and resume-link emails a Form Template sends.

Run it as `/flow-tool-kit:build-email-templates`, or just describe what you want and Claude picks it.

## What it's for

Designs and builds the emails a Form Template sends: a confirmation per form and a resume-link email for forms with Save Progress. They are Lightning Email Templates on Form Submission, so the form's own answers merge in.

## When it's used

By build-template, right after the template is built, so every form ships with its confirmation; or directly: add a confirmation email to this form.

## What you say

- "Add a confirmation email to this form."
- "Redo the confirmation for the scholarship form."
- "Add a resume-link email so people can come back to their saved form."
- "Write the thank-you email in the organization's voice."
- "Send a test submission and show me the email."

## Inputs

The form's plan (fields, program, form type), optionally the brand kit for the letterhead (logo, colors, button), and the org's Asset Library images. A form with no brand kit gets emails in its own look, the same as the form; the org's default logo still shows, and the org's saved brand color and fonts do not.

## Outputs

- A confirmation template per form, with a subject and body written for that form: a thank-you, what was received (key answers as merge fields), what happens next, and a contact. At least two paragraphs, a next step and a contact. When the form should look like its original, the email says only what is known: thanks, what was received and who to ask, with no promise the source or the organization does not make.
- One shared resume-link template with the resume button wired.
- Each change asked on its own, with "list it as a follow-up" as a choice: the deploy, the Form Template's email fields, a test submission, and deleting that test. A test goes to a fake example.org address, never a real mailbox, and is read back from the org.

## How it connects

- **Calls:** Nothing.
- **Called by:** [build-template](build-template.md); [form-design](form-design.md) draws the emails first. Reads the [brand-kit](brand-kit.md).

## Why it's valuable

Every real form needs a confirmation, and merge syntax and deploy order are easy to get wrong (direct fields only, never a relationship; images referenced by asset name; the unfiled public folder). This is one step proven by a test email read back from the org.

## Where it runs

claude.ai chat writes the emails and shows you the preview. With a Salesforce connector it creates each email template and names it on the form: two questions, each naming your org. It never turns sending on: it tells you what to turn on, on the Form Template, when you are ready. A name your org already uses is never made twice, and every value is read back and compared. Two limits, which Claude says each time: it cannot check the Default Workflow User or Deliverability, so check them in Setup; and the answers filled into the email are not shown, because no test email is sent from chat. A staff notification and the answers PDF's user are a deploy, from Claude Code. Claude Code does everything: the deploy, the staff notification, the answers PDF's user, and the test.

## Walkthrough demo

All names and data below are invented. Read the lines aloud as a video script: your words, then what Claude says and does, then the result.

**You:** Add the confirmation email for the Riverbend Arts Fund grant application.

**Claude:** I used your brand kit for the letterhead: the teal button and the logo. Subject: 'We received your Riverbend grant application'. Body: a thank-you with their name, a line with the project title and amount they requested, what happens next (a program officer will reply within 10 business days) and a contact. I also made the shared resume email for people who save and come back.

**Claude:** I asked before each change and you said yes, so I deployed both, set them on the template, and created a test application for a fake recipient at example.org, so nothing reaches a real inbox. I read the sent email back from the org: the name, project title and amount merged in, and the logo is in place. I removed the test records. To see it in your own inbox, submit the form once yourself.

**Result.** A confirmation and a resume email, attached to the form and proven by a test send.

[Back to all skills](../README.md)
