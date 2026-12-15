# Release 5.8

{% hint style="info" %}
**Install or upgrade:** get the latest release from the [Common-Unite install page](https://install.common-unite.com/products).

**Questions?** Ask in our [Slack community](https://common-unite.my.site.com/slack), or book a spot in our [daily office hours](https://calendly.com/common-unite/daily-office-hours).
{% endhint %}

## New features

### Explore Templates: 50 realistic starter templates

{% embed url="https://vimeo.com/1253707302" %}

The Form Template Catalog in **Explore Templates** now holds 50 starter templates, each built as a complete form a real organization could send. Every template is written for a made-up organization, with real-looking dates, prices, places and policies, its own colors and fonts, a banner photo, and a heading and short description on every page. Nothing is left in square brackets for a visitor to stumble on.

| Kind of form | Templates |
|---|---|
| Events | Event Registration, Webinar Registration, Group or Team Registration, Invitation RSVP, Event Planning Survey |
| Volunteers and community | Volunteer Application, Volunteer Shift Signup, Award Nomination, New Client Intake |
| Applications | Job Application, Scholarship Application, Grant Application, Housing Application, Program Interest Application, Partner Application, Membership Application |
| Surveys and feedback | Net Promoter Score, Customer Satisfaction (CSAT), Customer Experience Survey, Volunteer Feedback Survey, Event Feedback, Employee Engagement Survey, Employee Pulse, Training Evaluation, Market Research Survey, Product Feedback and Feature Priorities |
| Support, safety and privacy | Support Request, Incident or Safety Report, Complaint, Return, Refund or Warranty Claim, Data Privacy Request, Consent, Release or Waiver, Appointment Booking Request |
| Sales and business | Quote Request, Demo Request, Product Order Request, Vendor Registration, Customer Referral, Contact Us, Gated Content Download, Product or Warranty Registration |
| Giving, membership and sign-ups | Donation Pledge, Newsletter Signup, Membership Cancellation, Update My Details, Space or Plot Rental Request, Portal Registration |
| Staff forms | Employee Request, Expense Reimbursement, New Hire Onboarding |

What the templates show:

- **Questions that fit the answer.** Choice cards open only the follow-up questions that apply, pages appear only when needed, and people are added as repeating rows (team members, household members, references, line items).
- **Records made on submit.** Depending on the template, a submission makes or matches a Contact, Lead, Account, Case, Opportunity or Campaign Member, with the right Reason and Priority on a Case.
- **Built for site guests.** Every question sits on Form Submission, so a site guest needs no access to Contact, Lead, Account or Case; the conversion rules make those records after Submit. Most templates finish in one sitting. The ones with Save Progress need the guest save setup before you share them on a site, and the staff forms (Employee Request, Expense Reimbursement, New Hire Onboarding) are meant for signed-in employees.
- **Surveys that ask in words and open in survey mode.** Rating and agreement questions show their words (Strongly disagree to Strongly agree, Poor to Excellent) as survey buttons, or as a Likert matrix that becomes survey buttons on a phone, and each question section opens one question at a time. The stored answers are the same as before, so Form Analytics scores and the 0 to 10 Net Promoter Score questions read as they always have.
- **A note of what to replace.** After **Use**, each new form lists what to change to your own: the organization name, dates, prices, contact details and policies in the subtitle, page text, confirmation and offline messages and emails.

Forms you already made from the catalog are not changed; press **Use** on a template to get its new design. The nonprofit templates built for NPSP and Nonprofit Cloud come with the Flow Tool Kit: NPSP and Flow Tool Kit: NPC extensions, and show in Explore Templates with their own tag.

Learn more: [Guest Forms Quickstart: Set up the save override for guests](../how-to-guides/guest-forms-quickstart.md#6-set-up-the-save-override-for-guests).

### Explore Templates: photo cards, tags and a preview of every question

The **Explore Templates** tab has a new, consistent look:

- **A photo on every card.** Each card opens with a photo that says at a glance what kind of form it is, an icon, and a colored strip naming its group. The photo keeps its shape from a wide desktop to a phone. Templates from extension packages file under the group their category belongs to, so they look and filter like the starter templates.
- **More groups, each one small.** Giving and fundraising, Programs and services, Membership, and Grants and applications are groups of their own.
- **Tags on the card.** A row of small tags names the publisher (Flow Tool Kit, NPC, NPSP), the modes the form turns on (**Analytics**, **Stages**, **Survey**) and what **Use** makes (a Campaign, and records such as a Lead or a Contact). Search finds the mode tags too.
- **Rows that line up.** Titles keep to two lines and descriptions to three, so cards in a row are the same height, and cards run in title order.
- **Filters in view.** On a wide screen the header and filters stay put and only the cards scroll. On a narrow screen the filters sit above the cards.
- **A preview of every question.** **View Template** shows the form itself and nothing else, and every section shows its questions, the same as the form **Use** makes.

The photos ship inside the package, load only from your org and decorate the gallery card only: **Use** never copies a photo into the form it creates.

### Use Template makes a complete form of your own in one click

Pressing **Use Template** in Explore Templates now builds a complete, independent, active form in one step.

- **No name step.** The form takes the template's title. Use the same template again and you get "Event Registration 2", then "Event Registration 3".
- **Your own copy of everything.** Each Use copies every component the template uses under new names, so editing one form never changes another, and the catalog never changes a form after it is created.
- **Forms on your real records.** Template components can sit on Contact, Lead, Case, Opportunity, Account or Campaign Member with their field mappings, so a submission fills the real record.
- **A confirmation email in the template's words.** The form sends the package's built-in confirmation email with the template's wording, which you change in **Email Template Body (Confirmation)** on the form's settings. Forms with Save Progress send the built-in resume link email. Use creates no email template and names none.
- **A Campaign for event and list templates.** Templates marked "Creates a Campaign" make an active Campaign named like the form and linked to it, with the member statuses it needs (for example Attending, Maybe and Declined for an RSVP). Without permission to create Campaigns, the form is still created and the Campaign is skipped.
- **Placeholders pointed out.** If a template still has words in square brackets in its offline message, confirmation message or confirmation email, the template details and the message after Use list them.
- **Every copied component filed.** Each component Use creates gets a **Form Category/Tag**, a **Folder** named for the template and **Tags** for its group and "Template Catalog", so the copies are easy to find.
- **Nothing half-built.** If anything the template needs is missing (an object, field, flow, theme or permission), the details window names it and nothing is created. After Use, the message says only "*form name* is ready."

Use creates everything as you, with your own permissions, and needs the Form Builder (Administrator) or Form Builder (Manager) permission set; without one, Explore Templates says so before anything is created.

### Import a template by pasting its JSON

A template published as JSON, such as one from the Flow Tool Kit template library on the Common-Unite website, can now be imported in Explore Templates and set up exactly as if you had pressed **Use Template** on a card.

1. Open **Form Builder, Explore Templates** and choose **Import Template** in the header.
2. Paste the template's JSON and choose **Check Template**. You see its title, what it contains, its notes and the same live preview a gallery template shows.
3. Choose **Use Template**. You get an active form with its pages, fresh copies of its components, the built-in confirmation email turned on in the template's own wording and, where the template makes one, its Campaign.

A pasted template is checked strictly. The check lists every problem and saves nothing when the JSON is not a valid template, needs something your org does not have, still has words in square brackets, holds record Ids from another org, or names an image the package does not ship.

### Form Builder Managers can use Explore Templates

A user with the **Form Builder (Manager)** permission set can now browse Explore Templates, use a template and import one, as Form Builder (Administrator) users can. Form Builder (Manager) now includes the **Create Form Components** custom permission, which also turns on the create and edit component controls in the Form Builder for Managers.

### Convert to Metadata turns a section's custom design straight into a metadata form

Converting a Form Template section that holds its own custom design now saves that design straight to a new metadata form, the same way the Form Builder saves a form.

- **New names, every link kept.** The form and each of its sections, fields, rules and conditions get new names, built the way the Form Builder names a cloned form, and every link between them is rebuilt, so a rule that hides a field still hides it after conversion. Salesforce fields and objects, themes and other components keep their names, and the form keeps its label and description.
- **The section switches only when the form exists.** The window shows the section as Deploying until the new form's metadata exists, usually within a minute or two, then Complete. If the metadata never appears, the section is left exactly as it was and the window shows Failed, so you can convert it again. An edit made to the section meanwhile is never overwritten.
- **Clear refusals.** Converting is refused, with the reason and nothing saved, when the design has no sections or no fields, uses one name for two pieces, or shows or hides a section or field by a rule that is not in the design.
- **Read-only sections stop it up front.** If any section that uses the form is one the person converting can read but not edit, the conversion stops before anything is deployed and says how many sections and what access to ask for.

As with every Form Builder save, the new form also opens next in the converting person's Form Builder.

### Convert to Metadata runs with the converting person's own access

Convert to Metadata now runs entirely with the converting person's own access, and only Form Builder admins can use it.

- **Who can convert.** Converting needs the **Form Builder Admin** or **Form Builder Manager** permission set. On the Form Template record page, the Convert to Metadata action shows only to people who hold one of them, and both permission sets now carry everything the conversion window needs.
- **Every linked section must be visible.** Converting re-points every template section that uses the component, so the person must be able to see every Form Template. That is always true when Form Templates are shared publicly, the package default. If your org makes Form Templates private, the person needs **View All** on Form Template (Form Builder Admin includes it), or the conversion stops and says so.
- **A job status that cannot be checked.** If the person's access does not let them read the conversion's background job, the window keeps showing Deploying and says the job's status could not be checked. It never fails the conversion for that reason.

### Convert to Metadata: easier to find, with a clear finish

- **Where it sits.** Convert to Metadata now appears near the bottom of the Form Template's action menu, directly above **Delete**. Every other action keeps its place.
- **A clear finish.** While the conversion runs, each component in the window gets a green check as soon as it is converted, or a red error mark with the reason if it fails. When every component is converted, the window shows a large green check and "Conversion complete. The template sections now use metadata." If any component fails, the large check does not appear, so a partial conversion is never mistaken for a finished one.

### Profile and Role rules work for site visitors

{% embed url="https://vimeo.com/1252988790" %}

A site visitor who is not signed in has no user record for a form to read, and rules on the person's Profile or Role did not handle that: a question meant only for staff could show to a visitor, and a Visibility rule on a Site Design Block or other component waited for a profile that never came, so its content stayed hidden.

Now, for a site visitor, **Profile and Role both read as Guest**, and every rule compares normally: on form fields and sections, Form Template pages and sections, component Visibility rules and Site Design Blocks. A rule "Profile equals Guest" shows its content to visitors, and a rule on a staff profile, such as "Profile equals System Administrator", stays hidden from them. Use the word Guest as the value, not the name of your site's guest user profile. Rules on **Is Guest**, and signed-in users' Profile and Role rules, work as before.

Learn more: [Conditional Logic: User-Based Conditions](../form-configuration/conditional-logic.md#user-based-conditions).

### Likert matrix answers print in the Form PDFs

{% embed url="https://vimeo.com/1252803658" %}

A Likert Matrix section now prints its questions and answers in every Form PDF.

- **Full PDF** (Form Submission Print and the Form Template preview). The section used to print only its title. It now prints the matrix the way the form shows it: the scale across the top, one row per question and a filled circle under each answer, with every second row shaded. A Form Template preview prints the matrix with no answers marked.
- **Simple PDF.** Each row used to print the stored value, such as a number. It now prints each question with its answer's label from the scale, such as "Very good", including any option label set in the Form Builder.

An answer that matches no column on the scale prints as stored, so it is never lost. Answers always print as plain text.

Learn more: [Likert Matrix Sections: In the PDFs](../form-configuration/likert-matrix-sections.md#in-the-pdfs).

### Choice cards fit their text

A question shown as choice cards (the Visual Picker) drew every option as a tall box. An option with no icon or image showed a stand-in icon, so text-only choices looked like a row of identical empty boxes, and on a phone an odd number of cards left one alone on the last row.

Now every card without an image holds its icon (when it has one), its name and its description inside the card, and is only as tall as they need; cards in the same row share one height, and the name always shows. An option with no icon and no image is a plain text card. When the form is 480 pixels wide or less, these cards go one to a row with the icon beside the text. Cards with an image look as before. This applies wherever the form is shown: Flow screens, Form Templates on Lightning pages and sites, Repeater rows and Table edit forms.

## Bug fixes

### Forms, rules and setup screens recover from a dropped request

{% embed url="https://vimeo.com/1252417946" %}

Flow Tool Kit asks Salesforce for some things only once when a page opens. If the network changed or dropped for a moment just then, that one request failed and nothing said so:

- a page or section shown only to some record types could stay hidden, or show, for the wrong people;
- the Form Source settings on a Campaign or other source record could show "Not accepting submissions" with a blank Form Template and Theme, and saving the record then wrote those blanks over the real settings;
- a page section's settings could be saved empty, dropping its form choice;
- builder dropdowns (Category Tag, Likert scales, picklist values, Question Type, form and object choices, conversion status, Section Tag) came up empty;
- the Form Template's field inventory read as "no mapping problems" when the check never ran;
- Site Design Blocks and Record Visibility Gates could show content their rules should hide.

Each of these requests is now asked again, up to three times over a few seconds. If every try fails, content behind a rule stays hidden rather than showing to someone who should not see it, the Form Source settings and page section editor say "We couldn't load the current settings" and keep saving off so nothing is overwritten, and builder dropdowns say so. An error that would repeat on every try, such as no access to a field, is not retried.

This also fixes pages and sections with a rule on the user's **Profile or Role**, which were decided before Salesforce said who the user was and never looked again. They now wait for the answer and are decided again when it arrives.

### Picklist choices load even when the network blips

When the network changed or dropped for a moment while a form was loading, a failed request for picklist values left a picklist question with no choices, an address question's country and state lists empty, a rating scale with no scale, and picklist values in form text, button labels and the builder's rule, payment condition and query filter editors showing stored values or nothing.

Forms and setup screens now ask again, up to three times over a few seconds. If every try fails, the question says "We couldn't load the choices for this question. Refresh the page to try again." That message is the custom label `Picklist_Choices_Load_Failed`, so it can be translated or reworded.

### Form PDFs print formatting, not HTML tags

{% embed url="https://vimeo.com/1252803654" %}

Some PDFs printed HTML tags as typed where formatted text belonged. Fixed in four places:

- **The template name at the top of every page**, on all four print pages. A name with formatting tags printed the tags, and a name with a double quote left the header blank. The header now prints the name as plain text.
- **The page label in the bottom-left corner of the Full PDF** now prints the merged label with its formatting, as the Simple PDF already did.
- **Merge fields in the template footer text**, such as a custom label or a submission field, are now filled in.
- **The DynamicPDF example in the PDF and Zip Actions guide** now sets `escapeRichText="false"`, and the guide says what the default does: left out, it is `true`, and the PDF prints labels and rich text with their tags showing.

Any answer merged into the page label or footer prints as text, never as live HTML. The component's `escapeRichText` default is unchanged.

Learn more: [PDF and Zip Actions: Print any record as a PDF](../invocable-actions/pdf-and-zip-actions.md#print-any-record-as-a-pdf-laid-out-with-your-form-components).

### Table and repeater rows print their own rich text in Form PDFs

{% embed url="https://vimeo.com/1252803712" %}

In a Form PDF, a rich text column in a Table or Repeater section printed the main submission's value on every row instead of the row's own answer, so a row's own formatted notes and uploaded images never printed. Each row now prints its own rich text and its own uploaded image, on all four print pages, with images taking the width of their cell. Other column types already printed each row's own value and are unchanged.

### Form PDFs print answers the way the form shows them

{% embed url="https://vimeo.com/1252803645" %}

Three kinds of answer printed differently in the PDF than on the form. On all four print pages, in the answers and in table and repeater rows:

- **Long text answers keep their line breaks** instead of running together as one paragraph.
- **Choice questions print the label the respondent chose.** Picklist, radio, multi-select and checkbox group questions printed the stored value; they now print the label the form shows, from Customize Option Labels or the picklist, one per line for several choices.
- **Prepend and append text print around the answer**, such as a currency sign or "hours a week". A blank answer prints nothing.

### A form made with Use Template stays linked to its Form Components

Each page section that **Use** created looked linked to its Form Component but showed a snapshot taken at the moment of Use, so a later change to that component in the Form Builder never reached the form. Each page section Use creates now points at its Form Component the same way the Form Builder does, so an edit appears on the form at once, for staff and site visitors. A section on a form made before this release keeps its snapshot until it is switched from Custom to Component mode in the Form Builder, with its Form Component already selected.

### Use Template stays well inside Salesforce's query limit

A large starter template, such as Volunteer Application with ten components, used close to Salesforce's limit of 100 database queries in one save, so an org with extra automation on forms could see Use fail with "Too many SOQL queries". **Use Template** now runs fewer queries for every template, and the forms it creates are the same as before.

### Form Template Export keeps every page

Export on a Form Template left out pages set to **External Only**, pages with **Hide** checked and, for an external user, **Internal Only** pages, so Import recreated the template without them and gave no warning. The Export token now holds every page, whatever its Visibility and Hide settings, the same way Clone already copied them, and after Import each page keeps those settings. Who can export is unchanged.

### Site Design Blocks keep to the free version rule for every visitor

In the free version, Site Design Blocks work on pages with no record and on record pages of Account, Contact, Case, Lead and Form Template. A visitor who could not read the page's record could still get the block's content on another object's record page. The block now learns the record's object from its Id, so it shows the "Not available in free version" notice there for every visitor, and it never shows that notice by mistake in a licensed org.

Learn more: [Free Version: What It Includes](../getting-started/free-version.md#what-it-includes).

### Repeater rows and Table forms fit a phone

A Repeater row and a Table's New and Edit form laid themselves out as if they were on a wide screen, even on a phone: choice cards stayed side by side, radio answers stayed in columns, Device Size rules read Desktop, and vertical tabs stayed down the side. They now get the width the Repeater or Table measures, and follow it when the window or panel is resized. On a wide screen nothing changes.

Learn more: [Conditional Logic: User-Based Conditions](../form-configuration/conditional-logic.md#user-based-conditions).

### The Repeater Add button keeps its label on a phone

On a phone, or anywhere a repeater is 480 px wide or less, the row's Add button shrank to an icon with no words as soon as the first row was added. It now keeps the label you set (for example "Add a product") at every width, and so does the Import button. The other row actions still show as icons on a narrow screen, each with its name as the tooltip and for screen readers.

Learn more: [Repeater: Action Labels](../screen-components/repeater.md#action-labels).

### Card Spacing on Form (Dynamic Repeater) works on site pages again

{% embed url="https://vimeo.com/1253013299" %}

On a site page, the **Card Spacing** settings of Form (Dynamic Repeater) had no effect since release 4.48: cards side by side always sat 32 px apart and rows stacked with no space between them. **Above** and **Below** now add space above and below every card, and **Beside** sets the space between cards in a row. A repeater that never had Card Spacing changed gets the editor's defaults (Above none, Below small, Beside small), so its cards sit a little closer side by side and each row gets a small space below it; Beside medium gives the old 32 px gap. Other repeaters keep their spacing.

### The form banner has the same spacing on a site as on the record page

On an Experience Cloud site, a Form Template's banner title and subtitle sat tight together, so the banner looked squished next to the same banner on the internal record page, and on a staged form the "Draft saved" line overlapped the banner's top border. The banner now sets its own line spacing, the same everywhere, and "Draft saved" sits just above the banner, clear of its border.

### A Scale question scored 0 to 10 keeps its Net Promoter Score

In Form Analytics, a 0 to 10 Scale question whose scores were typed into Customize Option Labels lost its Net Promoter Score and dropped out of the template's headline NPS. A Scale question whose option scores run 0 to 10 or 1 to 10 now gets its Net Promoter Score whether the scores are typed in or left blank. Five-point questions and other custom scales keep their Average and Favorable as before. Results already counted show the change after **Refresh results** or the next Recalculate Results run.

Learn more: [Survey Results: Read the headline metrics](../form-template-framework/survey-results.md#read-the-headline-metrics).

### Application Form fields added in Spring '26 show in the Form Builder

A form built on Application Form did not list the fields Salesforce added to that object in Spring '26: Purpose, Requested Amount, Title, Application Status, Budget and Reference Record. They now show in a section's Fields tab like any other Application Form field, and the Strip Null Values action keeps their values. As with any object, Application Form is added once as a Form Object in the Form Builder (Select Form Object, Add New Object).

### A renamed Form Component keeps its new name after Save

In the Form Builder, a Form Component renamed and then saved with a quick confirm was sometimes saved under its old name. Save now always uses the name in the Form Component Name box, however quickly you confirm.

### A Form Component copied from another org saves in the Form Builder

A Form Component record whose design was copied from another org, for example with Data Loader, could not be saved in the Form Builder: it showed "Saving Form" and then nothing. The save now uses a record Id from the design only when that record exists in this org, and creates every other section, field, rule and condition fresh.

Learn more: [Export and Import Form Components: A component copied another way](../form-configuration/export-import-form-components.md#a-component-copied-another-way).

### A pasted design with a rule on a field this org lacks saves in the Form Builder

A custom design pasted from another org into a Form Template page section could not be saved when one of its rules tested a field this org does not have: **Save/Commit** showed "Saving Form" and then nothing. The design now saves as pasted. The rule that tests the missing field is still skipped when the form runs, until that field exists in this org.

---

Using LWR sites? [Publish your site after upgrading](https://common-unite.gitbook.io/flow-tool-kit-or-form-and-table-builder/experience-cloud/lwr-site-component-support) so it picks up the latest package code from the LWR cache.
