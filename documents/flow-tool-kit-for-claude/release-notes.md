# Release notes

What changed in each Flow Tool Kit for Claude release, newest first. How a release reaches you: [Update](README.md#update).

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
