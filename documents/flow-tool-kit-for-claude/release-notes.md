# Release notes

What changed in each Flow Tool Kit for Claude release, newest first. How a release reaches you: [Update](README.md#update).

## 2.2.7

2.2.7 makes new fields from chat fast: one yes for the whole list, the fields created together, and one check at the end.

### Before you start

- **The design systems are unchanged.** FlowToolKit Forms stays 2.2.4 and Site Blocks stays 2.2.2, so there is nothing to update there.
- **Nothing else changes.** Permission sets, choices added to a field, the form's records and the Claude Code path work as before. (#320)

### New fields from chat: one yes, created together, checked once

- **One yes for the whole list of new fields.** The question still shows every field with its label, type and object. After your yes, Claude creates all of them together, in parallel, instead of one at a time. (#320)
- **No discover or describe for fields.** The skill now holds the exact address (`POST /headless/metadata/CustomField`), the request shape and the Headless 360 skill that takes a new field, so Claude goes straight to creating them. Only if the connector refuses that skill does Claude look it up, once for all the fields, and send them again under the same yes. (#320)
- **A timeout no longer asks you again.** When a field's answer is lost or unclear (a timeout, a server error, no answer), Claude first looks for it by name. If it is there, it is kept. If it is not, it is sent once more under the yes you already gave. A field that is still not there after that, or one Salesforce refuses, is named with its own error once every answer is in, and Claude asks before trying again. (#320)
- **One check at the end.** Claude reads every new field's stored name back in one read, then reads their definitions together and checks them once. The result names each field that failed, what went wrong and what Salesforce stored. Salesforce's Tooling API returns a field's full definition for one field per query, so the definitions go out as one message of parallel reads. (#320)

Why it matters: in a live build, 11 new fields took about 17 minutes, with one connector timeout and a second yes asked for after it. Fields now go out together, and a retry from the list you approved needs no new yes.

## 2.2.6

2.2.6 makes the form you approve on the canvas the form that is built: short choice sets sit side by side, a whole name on a Contact or Lead is split on the canvas, and the build question names every change made since the canvas you approved.

### Before you start

- **The design systems are unchanged.** FlowToolKit Forms stays 2.2.4 and Site Blocks stays 2.2.2, so there is nothing to update there.
- **A plan drawn before 2.2.6 whose short choice set has a number of columns** is changed to side by side at its next drawing, and the drawing says so. (#312)

### The canvas you approve is the form you get

- **Short choice sets wrap at content width.** A question with four or fewer short choices (such as four vehicle checkboxes printed in one row on a paper form) now sits side by side and wraps at content width, the original look included. Before, a PDF's row could be copied as four fixed-width columns. A longer list keeps the columns you chose. If you really want set columns on a short list, say so and the design keeps them. (#312)
- **A whole name on Contact or Lead is two questions on the canvas.** Salesforce builds a Contact's or Lead's Name from First Name and Last Name, so a form cannot save one "Full name" there. The design now stops and asks for First name and Last name on the canvas, so the split is shown before you approve it, not made at the build. (#313)
- **The build question names every change since the canvas you approved.** If the plan changed after the canvas was drawn (a question added, left out, moved to another section, relabelled, a choice added or removed, required changed, a layout or a page text changed), the build question lists each one under "Changed since the canvas you approved", in chat and in Claude Code. Redraw and publish the canvas to see them there first, or answer the question with them named. (#313)
- **An address beside other questions.** The design's note about it now says to move them in the design, before you approve it, never at the build. (#313)

Why it matters: in a demo build, the approved canvas showed one Full name field and the home address inside the applicant's section, and the built form had First and Last name and a separate Home Address section, with nothing said. What you approve should be what you get.

## 2.2.5

2.2.5 keeps your form in its design canvas instead of in files, checks every yes the same way, makes a rebuild say what it takes off, stops a slow org from holding a build for good, names the questions a public form hides from visitors, and gives your brand pictures a way into the org from chat.

### Before you start

- **The design systems are unchanged.** FlowToolKit Forms stays 2.2.4 and Site Blocks stays 2.2.2, so there is nothing to update there.
- **A canvas drawn before 2.2.5 holds no plan.** To pick such a form up in a new chat, Claude says so and offers to draw it again. (#284)
- **Forms already built do not change until you rebuild them.** A rebuild also clears a submission map entry left behind by a question an earlier rebuild took off. (#294)
- **Your next build of a public form may name questions your visitors cannot see.** They were hidden before too; now you are told. When it names a permission set for the site's guest user, choose the narrowest one: a set that opens more than the form's fields opens that to anyone who is not signed in. (#295)

### Your form lives in its canvas

- **A chat ends with your canvas link, not a list of files.** Claude no longer hands you `plan.json`, `field-audit.csv` or `flow-tool-kit.json` at the end of a design, and no longer suggests adding them to a claude.ai Project. (#284)
- **The canvas keeps the form and your org's settings:** the org's name, edition, audiences, brand kit link and platforms, and your design system links. It never holds the org's alias or the connector's name, because you may share the canvas with a client. (#284)
- **To pick a form up in a new chat, paste its canvas link** and say what you want. Claude says in one line which form and org it found, and carries on. After a chat build, the form's Salesforce Ids go back into the canvas, so the next build updates the same form. (#284)
- **Ask for the files whenever you want them.** "Send me the files" still gets you the plan, the field audit and the settings file. A settings file you already keep in a claude.ai Project is still read; when it and the canvas disagree, the newer answers win, and Claude says which it used. Claude Code is unchanged: the files stay in your project folder. (#284)
- **A canvas that opens too small says why.** Each drawing prints the canvas's size and the zoom it opens at. If a canvas opens at 1% or shows a speck, Claude reads the published canvas back and names the board or note that caused it. (#263)

### Your yes

- **Adding a value to a global value set takes the same yes as everything else.** In Claude Code, a yes that adds something ("Yes, and add Closed as well") is refused and the question is asked again. Every plain answer that worked before still does. (#269)
- **A yes may repeat what the question already says.** "Yes, create that permission set. Please don't assign it to anyone." is a yes to a question that says the set is given to nobody. A sentence that asks for more, changes something or names someone is still refused. (#293)
- **"Yes, assign it to that user" is a yes.** When chat names one person to get a form's permission set, a plain yes, "that user" or "that person" is enough. When it names two or more people, name them. (#277)

### Building a form

- **A rebuild names each question it takes off a section,** by its label, in its update question. The section's submission map no longer keeps an entry for that question, and the build's warnings name what it left out. (#294)
- **A rebuild stops when it cannot read the words on a record,** and names the record, instead of keeping those words and saying nothing. A plan made by hand with a broken build entry stops at once with a plain message. (#274)
- **A slow org no longer holds the build for good.** In Claude Code, every call to your org has a time limit. A read with no answer in two minutes is tried once more; a save with none in five minutes is never sent again, because it may have been saved. Either way the build stops and says which call it was and what it had already written. If your org is known to be slow, set `FTK_ORG_CALL_SECONDS` to a longer limit before you build. (#278)
- **You can see what the build is doing.** It prints one line per stage while it runs, and reads every choice question's values for an object in one call instead of one per question. (#278)
- **Chat states your form's numbers from the plan.** The number of questions, pages and new fields, and whether Save Progress is on, come from the plan as it is now, and a change Claude says it made is made first. It no longer lists other forms in your org that this form does not use. (#277)
- **A form whose org is not in your settings file no longer borrows another org's settings:** no other org's edition, audiences, name prefix or field catalog. Claude names the org Id and uses the defaults. A settings file that is cut off is explained in plain words, with what to do. (#275)

### Public forms

- **The questions a visitor cannot see are named.** Signed out on a site, a question shows only when the site's guest user can read its field, and that includes Flow Tool Kit's own fields: Form Flow User opens only some of them. After every build, in chat and in Claude Code, you are told each question a site's guest user cannot read, on which site, and the permission sets that open it, so you can fix it in Setup before you share the link. (#295)

### Your brand

- **When chat cannot load your brand pictures into Salesforce,** or your form's logo, banner or tile is not in the org yet, Claude says so before anything is built and offers, in this order: Claude in Chrome loading them while you watch (when your chat has it), Claude Code loading them with the Salesforce CLI, or the steps to do it by hand in Files, with the exact name each picture must have. (#290)
- **When your website cannot be reached from chat,** Claude always gives an Owner the steps to allow just that site and its subdomains, then to start a new chat. (#277)
- **A form with no brand kit has emails in its own look,** the same as the form. Your org's default logo still shows; your org's saved brand color and fonts no longer appear on that form's emails. (#275)

## 2.2.4

2.2.4 makes the review canvas and the built form agree in more places, makes building from chat safer, always asks about your brand, puts questions about a person or an organization on the record they belong to, and adds five design rules from a form review.

### Before you start

- **FlowToolKit Forms has a new version, 2.2.4.** Site Blocks is unchanged and stays 2.2.2. Ask Claude to "check my Flow Tool Kit design systems": it offers the update and never replaces yours without asking.
- **Forms already built do not change until you rebuild them,** and a rebuild asks first, naming each thing it changes. (#249, #261, #262)
- **A plan drawn before 2.2.4 is stopped by the build,** with the words to draw it again. If a form shows gaps where its section titles belong, draw its plan again and rebuild it. (#249)
- **New forms look a little different inside Salesforce.** Every build now saves the question label weight, regular (400) unless your plan says otherwise, so Preview Form no longer shows questions in bold while the site and the canvas do not. A rebuild of an older form names this in its question. (#262)
- **A Divider heading nobody can read now stops the design.** A bookmark or pill heading on the packaged green was built before; drawn or rebuilt now, it stops and says what to change: the divider style, the Divider display, or a Form Theme with a darker brand color. The form in your org stays as it is. (#262)
- **A form built before 2.2.4 keeps its answers where they are.** A design that asks a person's details on Form Submission stops the next time it is drawn, with a note on how to move that section onto Contact with its Form Template Mapping, or you record why you keep it as it is. (#286)

### The canvas shows the form that gets built

- **Section headings show on the form.** A form drawn with colored section headings is built with them as bands, as the canvas draws them. Before, the canvas showed a navy band with white words and the form put those white words on white. (#249)
- **A heading nobody can read stops the design and the build.** Every page, section, address and divider heading is measured on what is really behind it, in chat and in Claude Code, and the message says what to change. (#249)
- **The form keeps its own heading band, card color, section color and label weight,** whatever your org's style defaults are, and a new form is built on the packaged Form Default theme or the one your plan names. (#249)
- **The banner, page heading and address heading are drawn as the form shows them,** and a section icon that would vanish on a band in your brand color is left off. (#249)
- **A page's own text and the footer are drawn.** The page's text sits under its heading, and every page and the review screen end with the footer's line and text, in the form's own color. Dividers and the bar beside an instruction are drawn in the colors the form uses. (#258, #259)
- **An address's parts carry their own labels,** the ones the form shows. (#262)
- **A picture that will not be on the form is not drawn as if it were.** A logo not loaded into your org is marked with a note, and the question before the build says so. (#262)
- **A Divider heading is drawn in the colors the form shows.** (#267)
- **A canvas nobody could see stops before it is drawn,** and the run names what made it open at 1%. (#263)

### Reading the form you bring

- **A section's number is written once.** "1 Section 1: Applicant Information" becomes "Section 1: Applicant Information". When the words cannot tell, nothing is changed and you are asked. (#255)
- **A framed section keeps its questions in its box,** including the ones that show only after an answer. A block you say is meant to stand under the box stays there. (#256)

### Building from chat

- **A form built in chat is compared as it goes.** Each page and section is compared with your design right after it is sent, and the form is called built only when every record matched. A difference is said in plain words. (#247)
- **A permission set your org already has can be used.** Claude finds it, reads all of it, and asks before giving it to anyone. A set that opens anything else is left alone, with why. A new set gets a name and a label of its own. (#248)
- **A rebuild empties the texts your design no longer has,** such as a page's old description, and the question names each one. A text you typed yourself in Form Builder stays. Your plan keeps the form's Id, so a build that stopped part way is finished, never made twice. (#266)
- **A yes in your own words goes through.** "That works. Yes, build it in Riverside UAT." is a yes. A condition, another org or a second request in the same message is still not. (#245)
- **A refused answer closes its question.** Chat asks again and shows the words that were refused; no piece of them counts. (#260)
- **A long question keeps its whole words.** Salesforce allows 40 characters for a field's label, so a new field's label is now cut at a whole word ("Which vehicles can you drive?", never "Which vehicles can you drive? (select al"). The build's questions and its comparison name each field by its whole question, with the shorter label beside it, and form migration's Field Plan cuts labels the same way. A field made earlier keeps its label; rename it in Setup if you like. (#291)

### Your brand

- **A new form asks about your brand.** With no brand named, Claude looks for your brand kit in your Claude account, names the one it finds and asks. A form for another organization never gets a kit without your yes. (#261)
- **A form never shows parts of two brands.** A form built without a kit now saves its own button text color, heading weight and button corners, so what shows is what the canvas drew. (#261)
- **Your brand is always asked about** when no brand kit is chosen or found, before anything is drawn. A website in your request or your form is where the brand kit starts. In chat, Claude asks for exactly what it could not read from the site. (#276)
- **The brand kit's picks page shows pictures.** The image library it needs is installed first, and a page without thumbnails says so and still shows the pictures from the website's own address. (#281)
- **In chat, when your website cannot be reached,** Claude gives an Owner the steps to allow just that one site. All domains is not needed. (#281)

### Questions about a person or an organization

- **On both editions, questions about a Contact, Account, Lead, Case or Campaign go on a form built on that object,** each field mapped on the Form Builder's **Form Template Mapping** tab. The packaged conversion flows fill the record, so a new field never needs a conversion flow change. (#286)
- **A design that asks those questions on Form Submission stops before it is drawn,** and the message names each question, the field it belongs on and the fix. Long answers, survey responses, consent and signature, and household rows still stay on Form Submission. If your org's own conversion reads them there, say so and the design records your choice. (#286)
- **An emergency contact or a reference goes on the Contact 2 fields,** so nobody's answers are written over the person filling in the form. (#286)

### Design rules from a form review

- **Agreements, waivers and policies are linked or shown** in a section that stays closed until the respondent opens it. The design check warns when a page asks for agreement to a document it neither links to nor holds. (#280)
- **Long answers get a taller box,** 120px instead of two lines, unless you set a height yourself. (#280)
- **A list an organization may want longer or shorter is one Repeater,** instead of numbered copies such as "Reference 1" and "Reference 2". (#280)
- **The stages overview shows the form's title only where your form does.** (#280)
- **An intro or About page is never empty.** It holds a real description, and the canvas draws the page's body text where the form shows it. (#280)

## 2.2.3

2.2.3 says who makes the plugin and where to ask for help.

- **One line says where to ask.** Join the Flow Tool Kit Slack community first; email is the second way. It is in both READMEs and on the Overview page of these docs.
- **Both READMEs open with the Flow Tool Kit by Common-Unite logo.** The public one lists four short Flow Tool Kit videos. GitHub shows the pictures; claude.ai shows their descriptions.
- **The plugin has an icon,** a support link and a documentation link, for a directory that reads them.
- **The Overview says what "check my Flow Tool Kit design systems" does** when Claude can't see your claude.ai artifacts: it asks for the link to your copy. To check the files the plugin ships, ask "Which Flow Tool Kit design systems does this plugin ship, and are their files intact?"

Nothing to set up. Forms, skills and both design systems are unchanged (Forms and Site Blocks stay 2.2.2).

## 2.2.2

2.2.2 lets you build a form from claude.ai chat, from your source to your org, with nothing to install on your computer. Your brand kit now lives in your Claude account instead of a file in your Salesforce org. A draft built in Claude Code is opened and checked before it is called done.

### Before you start

- **Getting the update.** In claude.ai it arrives on its own while **Sync automatically** is on. In Claude Code, turn on auto-update once, or run `claude plugin update flow-tool-kit@common-unite`; the new version loads in your next session, or after `/reload-plugins`.
- **Both design systems have a new version.** FlowToolKit Forms and FlowToolKit Site Blocks are both 2.2.2. Ask Claude to "check my Flow Tool Kit design systems": it offers to install them as new design systems and never replaces yours without asking.
- **A brand kit file in your org stays where it is, and so do your style values.** Nothing reads, changes or deletes that file any more, except to bring it into your Claude account when you say yes ([Your brand kit](#your-brand-kit)). The colors, fonts and logo already saved in the org's Form Style defaults stay, and your forms keep them.
- **To build from chat,** [Getting started](getting-started.md) says which connector to add, what your Salesforce user needs and how to set whether claude.ai asks before each write. Set the connector's write tool back to ask when you are done: it covers deletes too, although Claude deletes nothing from chat.
- **Did you ever paste a Salesforce auth URL into a chat?** Revoke it now: in Setup, open your user's detail page, **OAuth Connected Apps**, and choose **Revoke** beside Salesforce CLI.
- **If you counted on a saved brand kit filling the org's Global Styles during a build,** answer org-wide when Claude asks.
- **Forms already built are unchanged.** [Plans and drafts you made before](#plans-and-drafts-you-made-before) says what changes when you go on with one.

### Designing a form

- **One question, then a draft.** An open request ("can we build a new form template?") gets one plain question with a best guess. Bring a form, and the one question is whether it should look like your original (recommended) or be optimised for Flow Tool Kit. The look is never assumed. A request for advice is answered first.
- **What you did not say is an assumption you can correct.** The confirmation message, who sends the emails, Save Progress, images and who fills it in are taken as Claude's recommendation and listed under the draft. Only what stops the build is asked.
- **The canvas shows the form that gets built.** Show and hide rules read with their real condition, preset amounts and placeholders are drawn, and progress steps, Save Progress and the review page appear exactly when the form has them. A drawing that would differ from the draft stops the design.
- **Sensitive questions carry a small amber mark,** on the review only: income, health, a government ID, a bank account, a password or a date of birth. People who fill in the form never see it.
- **Suggestions are marked as suggestions.** A signature, an "I certify" statement or a County that an application lacks is drawn in a dashed box headed "Suggestion: not part of your form". Nothing is added until you approve it. An unanswered one never holds up the design, only the build.
- **A long form reaches its canvas in fewer steps,** because one command fixes everything the check found and draws. When no canvas can be made, Claude gives the real reason in one line.
- **In chat, the banner photo and logo draw on every form page,** and drawing the canvas asks for no permission to copy files. A picture over 2 MB is named and left out. The reply opens with its result, with no working note above it.

### Reading the form you bring

- **Google Forms:** a section reached more than one way shows for everyone who can reach it. When the paths cannot be written as one rule, you are told each path.
- **A fillable PDF** shows you what was read (pages, fields, required) to confirm, in the same message as the question about the look.
- **Who signs:** a signature on your form is planned as the signature pad from the start. A parent or guardian who signs beside the applicant is Contact 2, with signature and consent fields of their own, so nobody's answers are written over.
- **Ages and income:** an under-18 rule uses the calculated age, so it stays right every day. Income, benefits, assets, debts, rent and free lunch questions are marked sensitive.
- **Your dates, amounts and names stay as written.** One that looks wrong is listed under the draft. What a photo does not show is listed as unknown.
- **In chat, a form link is answered at once** with how to save the page and attach it, with no browser or connector tried.

### Building from chat

- **Chat builds the form in your org, start to finish,** through your own Salesforce connector. One question names your org and every page and section, and chat starts only on a plain yes, in your own words. It writes the form, its pages and its sections one record at a time, reads every one back and compares it, and only then says the form is built.
- **Every question has a field before the form is created.** When your org has no field for one, chat asks where the answer goes: chat creates the field, it uses one of Form Submission's generic fields, you add it by hand, or Claude Code does. A text field can have the length you choose.
- **Fields, the access to them, and who gets it are separate questions.** Chat makes one permission set of its own for the form and gives it to nobody until you name people. It says when a person is not active in the org.
- **No kind of org is blocked.** The question names the org and says so when it is production. Our own test builds ran in a scratch org. Chat reads first whether your org has a namespace and uses the names your org stored.
- **A choice can be added to a list of your own,** one at a time, after its own yes, on an object without record types.
- **Anything refused is a stop.** Chat says what is in your org and what is missing, deletes nothing, tries no other way, and goes on only when you say so. When an answer does not say whether a change was made, chat reads your org before anything else.
- **Chat knows it is chat,** whatever tools it has, and recognises your Salesforce connector by what it can do, whatever you named it.
- **Good to know.** Flow Tool Kit adds a Pre-fill Template record to every new form by itself, and chat tells you before it builds. Pages and sections you later drop from a design stay on the form until you remove them. Chat has no browser, so check the form in **Preview Form** before you share it.

### Not from chat yet

Claude says so plainly. [What works in chat](getting-started.md#what-works-in-chat) says how each gets done:

- Saving a flow, even as a draft.
- Turning a flow on.
- Turning a form's emails on (Send Confirmation Email, Send Save Progress Email, Recipients, Attach PDF).
- A new rich text field.
- A new time field, or a formula, lookup, roll-up, location, encrypted or auto number field.
- Anything for people who are not signed in.
- A change in a permission set that is inside a group.
- A choice on a field whose object has record types (Form Submission has them), or on a standard or a package's field.
- A choice in a global value set.
- A change to a permission set Claude did not make.
- Requiring permission to run a flow.
- A guest sharing rule.
- A test email.
- A new reusable form component. Its questions go on the form, complete.
- Reading a form from its link, or a whole FormAssembly account.
- Opening the built form to check it.
- A deploy: metadata components, Form Labels, custom components, Apex and site pages.

### Your brand kit

- **A brand kit is an artifact in your Claude account,** titled "<Organization> brand kit": a page you can look at, the kit file beside it with the same values, and the pictures. It is private until you share it, and an update keeps the same link. A renamed organization keeps its kit too, after Claude asks.
- **A later chat finds it by its title,** or by its saved link. With several, Claude asks which. With none, it asks for the link or goes on in the form's own style. It never looks in your Salesforce org for a kit, and another organization's kit is never replaced.
- **No kit file is written, updated or deleted in your org.** Only the pictures go there, asked first, and the colors, fonts and logo only when you say org-wide. One kit serves every org: a new org loads its pictures from the kit.
- **The brand goes on the form you are building and on no other.** Going org-wide, which changes every form, is asked every time, and only an answer that says org-wide does it.
- **Choosing is one numbered list:** logos, colors with their contrast, fonts, corners, photos and tone. Answer with numbers.
- **Every value is checked before it is used.** An SVG that is more than a drawing is not used, and Claude asks for a PNG of it.
- **A kit belongs to one Claude organization.** If you have a personal and a team account, a kit made in one is not seen from the other: open it where it was made, copy the text of **The kit file** at the end of its page into a file named `brand-kit.json`, and attach it. Claude Code reads a kit only when it is signed in to the same Claude organization.
- **Do you have an older kit file in an org?** It is titled `brand-kit`, or `brand-kit-` and a name, in the Asset Library. Claude offers once to bring it in, shows what it says, and on your yes makes it an artifact. You can also ask "bring our old brand kit into Claude". The file stays in Salesforce, and you may delete it.

### Building a draft, and checking it

- **In Claude Code, every build ends by opening the form** the way a visitor does, signed out, and comparing what draws with the approved design: each question and its choices, preset amounts, section titles, table columns, component names and every rule both ways. The report's first line is the verdict: *passed*, *FAILED* with each difference named, or *not verified* with the Preview Form steps. It types fake data, never submits and never signs in. It needs Node and Playwright's Chromium (`npx -y playwright@1.47.2 install chromium`, once), a sandbox or scratch org, and a public page that shows the form. Without them the draft says "Not verified" first.
- **Nothing is on a draft that you did not see.** A new template no longer keeps the package's stock review line, confirmation email or confirmation message.
- **An existing field before a new one.** Standard, packaged and your own fields are checked first, and the reason none fits is kept in the plan. A missing choice is named and offered, never swapped for something close. A choice that belongs in a global value set is its own question, in Claude Code, and names every field that uses the set.
- **One question for new fields,** with every field, the permission set and who gets it. A field you cannot see is not called missing, and a choice with an apostrophe is found.
- **Pictures are written by the name your org serves them under.** One that cannot show stops the build with the reason.
- **The kit's heading color, button corners and heading weight are written to the form,** and a missing one is reported.
- **Choices that do not fit their field stop the build,** and a name family you ask for is never changed in silence.
- **Every component the build makes is active.** If a form you already built shows visitors "Form Name is Not Valid", check that its Form Components are active and that the guest sharing rule on Form Component covers them.

### Emails and access

- **Email templates from chat.** Chat creates each template, then names it on the form, as two questions, and reads both back. It never turns sending on and sends no test email. Check the Default Workflow User and Deliverability in Setup.
- **In Claude Code, each change for an email is its own question:** the deploy, the form's email fields, the test submission and deleting that test. A test goes only to `ftk.test.recipient@example.org`, and any other address is refused.
- **Access from chat.** Chat finds the cause of an access error and, each after its own yes, gives access to a flow or an Apex class in the permission set it made for the form, and gives that set to the people you name, saying what it opens. Never a set it did not make, a profile's or a package's, and never anything in system mode.
- **An access error in Claude Code** starts with the usual causes and what your org already rules out, then asks which site and form. A debug log comes last and is its own question.
- **The guest audit never reports a clean run after a failed query.** It takes an exact site, counts identical sharing rules once, and no longer rates a sensitive-sounding field with an empty or default value as high. A script that reads its exit code: 3 now means an incomplete run, or a page the live pass could not leave.

### Conversions and repeating rows

- **Repeater or Table is decided by your look and by what a row is.** A table your form prints stays a Table in the original look. Otherwise people typed in full are a Repeater, up to about ten, and short records are a Table when there are many. Claude says which and why.
- **The numbers you gave are the numbers built.** "One to eight people" is a minimum of 1 and a maximum of 8. "About 20 shifts" sets no maximum.
- **Tables:** row indicators off, plain rows, New, Edit and Delete on. A Table whose window would open with missing questions, or with no column headers, stops before the build.
- **Rows of people become Contact 2, in every kind of org.** The main person stays Contact 1.
- **Prefill is settled before the build,** and the Section Tag is named.
- **"Save my answers to records" starts with a count,** such as "10 of 23 fields reach the Contact", lists the rest, and names the packaged route first.

### Site pages

- **An LWR site's preview is drawn as LWR, and an Aura site's as Aura.**
- **In Claude Code, the phone check measures a real phone.** Each artboard is checked in a window of its own width, 390 pixels for the phone. Anything past the edge, cut off, side by side on a phone or not drawn is named.
- **Site Blocks at phone width:** a Repeater is one card across and columns stack. An empty Repeater shows its message, and sample cards draw their button.
- **Tabs on an Aura site fold into a More menu** on the canvas, as Salesforce does on your site.
- **Every LWR report says to publish again after an upgrade** and gives the FlowToolKit LWR Support status.

### What changed for the better everywhere

- **Claude never asks for a login in a conversation and never takes one:** no password, token, consumer key or secret, or Salesforce auth URL. Paste one by mistake and Claude does not use or repeat it, and tells you where to revoke it.
- **A refused command stays refused.** A refused read may be done only by the plugin's own command or Claude's file reader, on the plugin's and your project's own files. A refused edit of a local file may be made only by the plugin's own command.
- **"What do we already have for an address?"** is answered from the org catalog: every component and section that asks for it, with its fields and where it is used.
- **Long pages are read in chat without a permission prompt.**
- **The design system check compares your copy's files** with the ones the plugin ships, one by one, so an older copy is called older.
- **The previews show the package's own colors again.** Some had lost their values, so a Compact banner could draw white on white. Examples that had come up empty are complete again, with invented names. Only previews and canvases were wrong, never your forms.
- **Pulling a form into a project** asks which org once when none is saved, and reports every name it changes for another org.
- **The docs put chat first,** with one list of what is not from chat yet.

### Plans and drafts you made before

Nothing to change in a form already built. When you go on with an older plan or draft:

- **Take the org catalog again,** so the check for existing fields sees every field. The first list of new fields may stop once: Claude corrects the plan and does not ask you.
- **A plan made from a form you brought, with no look recorded,** asks once at its next drawing: like your original, or optimised.
- **Rows of people saved as Contact 1** stop the next build, which names the section. Convert the rows still waiting, move the questions to the Contact 2 fields, set the Contact 2 rule and build again. The people those rows already became stay as they are.
- **A Repeater or Table spec saved earlier** needs a few new answers (what a row is, whether your form prints it as a table, prefill, and for a Table its columns and window questions). The check names each one.
- **An optional signature pad with no answer of yours recorded** becomes required at the next drawing or build, and Claude says so.
- **An under-18 rule with a fixed date** should become Age (Calculated) less than 18.
- **A framed section heading with a subtitle** now puts the subtitle under the heading (Title on Border). A checkbox drawn as two choices with no labels of its own gets Yes and No.
- **Rebuild a draft** to replace the package's stock review line and confirmation texts on it, or when its logo is missing for visitors.
- **A site canvas of an LWR site** is drawn right the next time it is drawn.

### What our test runs have not shown yet

Each of these is built and tested in code, and we have not yet watched it happen. Check it the first time you use it:

- **Brand kit:** a new kit published by this version's own steps, a vague answer about going org-wide and the numbered list in chat, the kit's colors on a drawn canvas, a kit with more than 16 files, two kits with one title, and bringing in an older kit file from an org.
- **Chat:** any change in production, anything for people who are not signed in, and a chat offered a login turning it down.
- **Emails:** the answers filled into an email made from chat, and Claude Code's email questions one by one in a live build.
- **Claude Code:** a missing choice added in an org, in a global value set or not, and a rebuilt form's logo seen by a visitor.
- **Forms:** the under-18 rule answered both ways in Preview Form, and a new Table's window and headers on a live page.
- **Sites:** on a published canvas, the LWR drawing and Site Blocks at phone width; the new report lines on a live site, and Tabs on a live LWR page.
- **Access:** on a real site, starting a flow without a browser, and the guest audit's live pass to a form's last page.
- **Cowork and the desktop app's Code tab:** not tried with this version.

### Known problems

- **An existing design system copy in chat:** in one of three test chats Claude recorded it without comparing its files, and in all three it wrote that day as the install date. The canvas is right either way, because it draws with the plugin's own files. Ask "check my Flow Tool Kit design systems" to have it compared.
- **Changing a brand kit that has no website:** Claude writes the changed values itself instead of from a website scan. The results were right in our test chats; read the summary before you say yes.
- **Some Illustrator SVG logos are refused,** because of how the file is encoded. Send a PNG when Claude asks for one.

## 2.2.1

2.2.1 fixes four problems found while testing 2.2.0. Nothing to change in your org or your plans.

### Before you start

- **Getting the update.** In claude.ai it arrives on its own while **Sync automatically** is on. In Claude Code, turn on auto-update once, or run `claude plugin update flow-tool-kit@common-unite`; the new version loads in your next session, or after `/reload-plugins`.
- **Your design systems are unchanged.** FlowToolKit Forms is still 2.2.0 and Site Blocks is still 2.1.0.

### What changed

- **A refused change stays refused until you name another way.** After a permission, a guard or the org refuses a change, "continue" or "go with your recommendation" no longer counts as a yes to make the same change by another route. Claude repeats what was refused and the command that would do it, changes nothing in the org, and waits. Only your own yes that names the other way opens it, for example "yes, create the permission set assignment with `sf data create record`".
- **build-template stops at a refused deploy or assignment.** If deploying the new fields or assigning their permission set is refused, the draft is not built and the assignment is never made another way unless you ask for it by name.
- **Preset gift amounts reach the draft.** A number question with preset amounts, such as $35, $75 and $150, now shows those buttons in the built form, with Other when you allow it. The minimum, maximum and step of a stepper or slider are written too, and the read-back compares them with the plan.
- **In claude.ai chat, the design's images are placed in the canvas files,** so designing a form no longer copies a photo or uploads an image to the canvas. The plugin's own folder is only read.
- **"Can we reuse what the org already has?" gets all three choices.** org-catalog hands the question on to ftk-start and build-form-component, so you see reuse, extend and new side by side, with a recommendation.

## 2.2.0

2.2.0 is about trust and fidelity. The skills now wait for your yes before anything changes your org, keep a converted form looking like the original when you ask for that, and build complete drafts instead of quietly dropping questions. Sessions also start lighter, so you have more room for the form itself.

### Before you start

- **Getting the update.** In claude.ai it arrives on its own while **Sync automatically** is on. In Claude Code, turn on auto-update once, or run `claude plugin update flow-tool-kit@common-unite`; the new version loads in your next session, or after `/reload-plugins`.
- **Your Forms design system has a new version.** The FlowToolKit Forms kit is now 2.2.0 (its Table section changed, below); Site Blocks is unchanged at 2.1.0. If you installed your own copy in claude.ai, ask Claude to "check my Flow Tool Kit design systems". It offers to install Forms 2.2.0 as a new design system and never replaces yours without asking.
- **Plans made with 2.1.0 that hold a Repeater, a Table, or a new or extended record component** need that piece checked once by its own skill before build-template builds them. build-template names the skill and the command when it stops. Nothing else in an older plan needs to change.
- **Design forms with Opus 5.5.** We recommend Opus 5.5 whenever you design or convert a form: choose it in the model menu in claude.ai, or with `/model` in Claude Code. [Getting started](getting-started.md) says the same.
- **NPSP and Nonprofit Cloud orgs:** a form that saves people now recommends the Flow Tool Kit extension for your platform first, with its install plan link (below).

### Your org changes only on your yes

- **Every deploy, rebuild or record change is asked for in its own message, and the turn ends there.** A request that names the goal is not the yes, and an earlier yes does not cover a later rebuild. This covers every skill that changes the org, and form-design asks once before rebuilding a built draft after a review change.
- **A refused or failed change is a stop.** Claude reports the exact message and lists it as a follow-up. It never tries a second route to make the same change.
- **No more validate-only deploys.** convert-to-metadata, consolidate-sections, build-site-pages and new-record-page-form used to run a check deploy against the org first. Each deploy now runs once, after your yes. A Salesforce deploy is all or nothing, so a bad one still fails whole and changes nothing. Writing a file locally is never taken as a yes to deploy it.
- **Test emails go only to a fake address.** build-email-templates sends its test Form Submission to `ftk.test.recipient@example.org`, never your mailbox, an admin's, a client's or an org address, even one you offer. Its check fails if a test email went anywhere else. The read-back proves the content, the merge fields and the send; to see the email in an inbox, submit the form yourself.

### Converted forms follow the original

- **You choose the look up front.** When you bring a source form, the first round asks whether the result should look like your original or be optimised for Flow Tool Kit. With the original look, the original wins over the house layout rules, and every change from it is listed for you.
- **What the original look keeps:** the page count, one source line per grid row, labels exactly as printed (an "(optional)" stays), the source's heading, tagline and logo, colored and square section bands at the source's own size, and simple dividers between groups. Nothing is added that the source does not print, such as a subtitle, help text or an extra question, unless you approve it. build-template no longer asks for subtitles and page descriptions on an original-look form.
- **The original look keeps the source's own words.** Labels, titles, descriptions, help text, choices and the stated time stay word for word: "About 20 minutes" stays as printed, and the page times add up to it. Claude writes no text of its own in this mode except a confirmation message, a confirmation email when the form collects an email address, and the closed message, all shown on the design so you can edit or remove them before the build.
- **The canvas shows every text the build writes,** the closed message too, so what you approve is what lands in Salesforce. Every form now gets a general closed message with the form's name written in, such as "Volunteer Application is not currently accepting responses. Contact us if you have any questions.", which you can edit on the design and later in Salesforce.
- **Signatures are the built-in signature:** printed name, date and the signature pad in one section. A typed name alone is stopped. An "I certify" statement is shown once.
- **Addresses always use the Address section.** County and other questions go in their own section. A combined address no longer claims to need State and Country picklists.
- **A table on the paper becomes a Table section**, drawn the way Flow Tool Kit renders it: read-only rows, New and Edit in a window that asks every question of the row, no required marks in the headers, and no row tints.
- **Short multiple-choice lists sit side by side;** long lists stay one per row. Existing plans pick this up on their next run.
- **Sensitive fields are built as you asked.** The skills no longer second-guess whether you should collect a field. Guest security stays in the build, in one plan line at most.
- **With no brand kit,** the first draft takes its colors, logo and fonts from the source document.
- **Multi-page forms outside stages mode** no longer show the page indicator dots; each page gets a page header instead. The first section of each page has no top gap.
- **Every PDF is checked for fillable boxes first,** with nothing to install. A flat PDF is named as having no fillable boxes in the first reply. A fillable PDF shows its field count and split (text, choices, signatures, required) for you to confirm before any design. If reading the boxes needs the pypdf package and it is not installed, Claude stops, says so and offers `pip install pypdf`, and designs nothing from the printed text unless you say to.

### Complete drafts

- **A draft is complete, or it says why not.** When a question needs a field the org does not have, build-template lists every new field (label, API name, type and object) and asks once. On your yes it creates them all, with the permission set grants, and the draft has every question. A packaged field is used only when it really fits: the design check refuses one whose picklist values or type do not match the question.
- **Without the yes, nothing is created** and every waiting question is named. A short draft is built only if you choose it.
- **In claude.ai chat,** a draft that needs new fields stops before writing anything and hands the whole draft to Claude Code, with the fields and the questions that wait on them. Chat builds no short draft.

### Saving people: households by org type

- **org-catalog reads your org type** (NPSP, Nonprofit Cloud or regular Salesforce) and whether the Flow Tool Kit extension for that platform is installed and wired in.
- **NPSP or Nonprofit Cloud with no extension:** Claude strongly recommends installing it first, with the install plan link, and sets no conversion until you decide. If you decline, it builds the template, pages and sections, sets no people conversion, and says so once.
- **With the extension,** new-mapping-flow sets the template's conversion values and each member section's rule for you. build-template stops with a pointer to the install plan when the org lacks a picklist value the conversion needs.
- **Regular Salesforce:** Account conversion, with Contact 1 (and Contact 2) added to the Account. No householding and no household name question.
- **No household name question is added.** The conversion names the household, from Contact 1's last name when the form has no company name.

### Every specialist skill really runs

- **Each hand-off loads the next skill with the Skill tool** (in chat, it reads that skill's instructions), so its rules and checks always run.
- **build-template checks the specialist work was done.** It refuses a Repeater or Table section that build-repeater or build-table did not write, and a new or extended record component that build-form-component did not check. If a checked piece changes afterwards, the check runs again before the build.
- **form-design never builds.** A rebuild goes to build-template.

### Lighter sessions

- **Shorter skill descriptions:** the plugin adds about 3,300 fewer tokens to every session start and every subagent, with every test prompt still loading the same skill.
- **ftk-start and org-catalog are about a quarter smaller.** Detail needed at one step now sits in a reference file that the step names, and nothing was dropped.

### Questions and connections

- **Questions are multiple choice:** recommended answer first, an Other option, at most four a round, and never a question already answered. Memory and earlier chats are treated as hints and confirmed in one line.
- **Claude names or confirms which Salesforce connector to use,** keeps a live org's connector for reads, and saves the choice with the org in `flow-tool-kit.json`.
- **build-email-templates** never refuses wording you approved (a missing next step is a warning), counts a Contact email mapped to Contact 1 as the recipient, and asks for image text only when there are images.
- **Two platform facts corrected:** Apex 75% test coverage is org-wide, not per class, and an inline picklist can be promoted to a global value set.

### Design system

- **The Forms kit draws the Table section as Flow Tool Kit renders it:** read-only rows, a window for New and Edit, buttons above the table outside its border, no seeded blank rows and no record-limit line.

### Docs

- **New [Getting started](getting-started.md) guide:** install the plugin, connect your Salesforce org in Claude Code or claude.ai chat, check the org is ready (Flow Tool Kit 5.3 or later), a first five-minute win, and working with several client orgs.
- **Connecting chat to your org, corrected:** copy the server URL from the server's page in Setup instead of building it, look for the name Setup shows (**Headless360 (H360) MCP Server**), a Salesforce beta under its Beta Services Terms, and in a scratch org deploy the External Client App as metadata (the five components and their settings are listed). The app must have **Require secret for Web Server Flow** off, because the connector sends no secret; if Connect approves but the connection then fails, Login History shows "Missing Consumer Key Parameter". On Team and Enterprise, the Owner adds the connector with your own OAuth client and each member connects.
- **Keep your sessions lean:** turn off connectors and plugins a project does not use, per project in Claude Code and per chat in claude.ai.
- **How updates arrive,** for claude.ai, a Team or Enterprise Owner, and Claude Code.
- **The install's "1 userConfig option not yet set" message** is the optional FormAssembly access token. You can ignore it, or set it later with `/plugin configure flow-tool-kit@common-unite`.

## 2.1.0

The design systems ship inside the plugin, so there is no separate download or attach step. Site previews use SLDS plus Flow Tool Kit's own CSS. Any form or site request starts with ftk-start, which picks the right skills for you.
