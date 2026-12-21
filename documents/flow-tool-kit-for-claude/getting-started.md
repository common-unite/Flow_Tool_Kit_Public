# Getting started

This page takes you from nothing installed to your first Flow Tool Kit form designed by Claude, in four steps: install the plugin, connect a Salesforce org, check the org is ready, and run a first prompt. Set aside about 30 minutes the first time. Most of it is the one-time org connection.

**You can do all of it, up to a finished form, in claude.ai chat.** There is nothing to install on your computer, and no Claude Code or GitHub to learn. Claude Code is there when you want to grow into a fuller workflow: projects, deploys, Apex, site pages.

**You need:**

- **A Claude plan.** Free lets you read a form and see a design in chat. Pro or higher runs the whole workflow: chat puts the form in your org through your Salesforce connector, after you say yes, and Claude Code adds deploys. [Which Claude plans work](README.md#which-claude-plans-work) has the details.
- **A Salesforce org.** Start in a Developer Edition, a scratch org or a sandbox if you can. Claude changes any org, production included, only after you say yes to a question that names it.
- **Flow Tool Kit in that org,** version 5.3 or later (5.4.0.2 is current). Step 3 covers it.
- **Opus 5.5 for designing forms.** We recommend it whenever you design or convert a form: choose it in the model menu in claude.ai, or with `/model` in Claude Code.

## 1. Install the plugin

Install it once on each surface where you work. A plugin added to your claude.ai account also reaches Claude Code when you sign in to Claude Code with the same account.

### claude.ai (chat and Cowork)

1. Open **Customize > Plugins** and select **Add marketplace** (in the **Add** menu).
2. Paste `https://github.com/common-unite/flow-tool-kit-claude` and add it.
3. Select the **flow-tool-kit** plugin and select **Install**. Open it to check that its 26 skills are listed.
4. Check that **Code execution and file creation** is on in **Settings > Capabilities** (called **Create and edit files** in the newer settings layout). Skills do not run without it. On Team and Enterprise an Owner manages it in **Organization settings > Plugins & skills**.

**Team and Enterprise:** members see **Add marketplace** only while an Owner has **User-created skills** turned on in **Organization settings > Plugins & skills > Policy**. An Owner can also give the plugin to everyone, in one of two ways: sync a private copy of the repository kept in your own GitHub organization (claude.ai does not sync a public one), or upload the plugin as a `.zip`. [Team and Enterprise Owners](README.md#team-and-enterprise-owners-optional) has the steps. If you are a member and cannot see the option, ask your Owner for either one.

### Claude Code

From your shell:

```bash
claude plugin marketplace add common-unite/flow-tool-kit-claude
claude plugin install flow-tool-kit@common-unite
```

If the install ends with "1 userConfig option not yet set", you can ignore it: that option is the optional FormAssembly access token, needed only to read forms from your own FormAssembly account through its API, and you can set it later with `/plugin configure flow-tool-kit@common-unite`.

If your computer has no GitHub SSH key, set `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` first so the install clones over HTTPS. Then turn on updates once: run `/plugin`, open **Marketplaces**, select `common-unite`, then **Enable auto-update**. More on updates: [Update](README.md#update).

## 2. Connect your Salesforce org

Where you work decides how Claude reaches the org:

| Where you work | How Claude reaches the org | What it can do there |
| :- | :- | :- |
| claude.ai chat | A Salesforce connector added to your claude.ai account | Reads, designs, and builds the form, its fields, the access to them and its email templates, each after your own yes. **Not deploys** |
| Claude Code (on your computer or on the web) | The Salesforce CLI (`sf`), signed in as you | Everything chat does, and deploys |

Start in chat: it takes a form from your source to your org. Set up Claude Code when you want a project folder and deploys: metadata components, Form Labels, custom components, Apex, site pages.

### In claude.ai chat

Chat has no Salesforce CLI, so it reaches the org through a **connector**. Salesforce runs connectors for this, called **Hosted MCP Servers**, and you add one to Claude as a custom connector. Salesforce supports them on production, Developer Edition, sandbox and scratch orgs.

**Which server.** Use Salesforce's **Headless360 (H360) MCP Server** (API name `platform.headless-360`). One connection gives Claude the org's objects and fields, SOQL queries and record changes, and it reaches Setup too: new fields and access. It is the server our chat tests ran on. It is a beta. If it cannot be turned on in your org, use **SObject All** instead: a released server that runs SOQL queries and creates, updates and deletes records, and nothing more. With it, a field the org lacks is added by hand or in Claude Code. The steps below are the same for both.

Claude's connector directory also lists the H360 server as **Salesforce - Beta**. That listing belongs to Salesforce's own beta plugin for Sales Cloud Enterprise, open only to organizations Salesforce approves, so add the server as your own custom connector as shown here.

**claude.ai may suggest that listing on its own.** When your request mentions Salesforce or names an org and no Salesforce connector is on in the chat, claude.ai can show a card titled **Salesforce** or **Salesforce - Beta**, above the reply or in place of it, and say it is turned off for this chat. It is not a connector you added, and most organizations cannot use it. Don't turn it on: turn on your own Headless 360 connector from the **+** menu, or reply **"no org"** and Claude reads and designs your form without one, with every Salesforce name marked to verify.

**Check the cost first.** Salesforce says its hosted MCP servers are intended for customers with Flex Credits, and server use may be billed. Before you turn one on in a client's org, check with the client's Salesforce account team.

**In Salesforce** (a System Administrator, once per org):

1. In Setup, enter `MCP Servers` in Quick Find and open **MCP Servers** (under **API Catalog**). Open **Headless360 (H360) MCP Server** (or SObject All) and select **Activate**. It is active at once. The H360 server is a Salesforce beta feature, so its use falls under Salesforce's Beta Services Terms. Activating it is one click with no terms dialog, so in a client's org agree it with the client first.
2. On the same server page, copy the server's **URL**. That is the server address you give Claude below.
3. In Setup, open **External Client App Manager** and select **New External Client App**. Fill in the basic information, then:
   - Under **API (Enable OAuth Settings)**, select **Enable OAuth**.
   - **Callback URL:** `https://claude.ai/api/mcp/auth_callback`
   - **OAuth Scopes:** **Access MCP servers (mcp_api)** and **Perform requests at any time (refresh_token)**.
   - Under **Security**, select **Issue JSON Web Token (JWT)-based access tokens for named users**, and leave the other options off.
   - Turn **Require secret for Web Server Flow** off. The connector sends no secret, so with it on the connection fails.
   - Select **Create**. The app can take up to 30 minutes to start working.
4. In the app's **Settings**, open **Consumer Key and Secret** and copy the **Consumer Key**. It is a public identifier, not a password.
5. Recommended: in the app's **OAuth Policies**, set **Refresh Token Validity** to 30 days or less and turn on **Refresh Token Rotation**. To let only some people connect, require a permission set there and assign it to them.

**In a scratch org,** deploy the External Client App to it as metadata from your project with `sf project deploy start`; no Dev Hub package is needed. The app is five components, with the same settings as above:

| Metadata type | What it holds |
| :- | :- |
| `ExternalClientApplication` | The app: label, contact email, distribution state `Local` |
| `ExtlClntAppOauthSettings` | OAuth scopes `RefreshToken, MCP` |
| `ExtlClntAppGlobalOauthSettings` | Callback `https://claude.ai/api/mcp/auth_callback`, PKCE required, JWT tokens for named users on, refresh token rotation on, and no secret required anywhere: `isConsumerSecretOptional` true (Require secret for Web Server Flow off), `isSecretRequiredForRefreshToken` and `isSecretRequiredForTokenExchange` false |
| `ExtlClntAppConfigurablePolicies` | The app enabled, with its OAuth plugin on |
| `ExtlClntAppOauthConfigurablePolicies` | Who may connect, and the refresh token validity (30 days or less) |

Leave the consumer key and secret out of the files: Salesforce generates them on deploy. To read the Consumer Key afterwards, retrieve `ExtlClntAppGlobalOauthSettings` with `sf project retrieve start`; no email verification code is needed. Keep the retrieved file out of any repository you share.

**The server address** is the URL you copied from the server's page in Setup; copy it rather than building it by hand. It carries the org's My Domain name, which ties the connector to that one org and matters once you work with several (see [Working with several client orgs](#working-with-several-client-orgs)). As a check, an H360 address looks like this:

| Org | Server address |
| :- | :- |
| Production | `https://api.salesforce.com/platform/mcp/v1/d/<my-domain>/platform/headless-360` |
| Developer Edition | `https://api.salesforce.com/platform/mcp/v1/d/<my-domain>/develop/platform/headless-360` |
| Sandbox | `https://api.salesforce.com/platform/mcp/v1/d/<my-domain>--<sandbox-name>/sandbox/platform/headless-360` |
| Scratch | `https://api.salesforce.com/platform/mcp/v1/d/<my-domain>/scratch/platform/headless-360` |

`<my-domain>` is the org's **My Domain Name** (Setup, **My Domain**); a sandbox adds two hyphens and the sandbox name. An SObject All address ends in `platform/sobject-all` instead.

**In Claude:**

- **Pro, Max and Ultra:** open **Customize > Connectors**, select **Add**, then **Add custom connector**. Give it a name you will recognize (for example `Riverbend UAT`), paste the server address and select **Continue**. Under **OAuth client**, choose **Use your own OAuth client**, paste the Consumer Key as the **Client ID**, leave the secret blank and add it.
- **Team:** only an Owner or Primary Owner can add a custom connector. The Owner opens **Organization settings > Connectors**, selects **Add**, then **Custom** and **Web**, fills in the same name and address, chooses **Use your own OAuth client** and pastes the Consumer Key as the Client ID, with the secret blank. Each member then selects **Connect** in **Customize > Connectors**. **Enterprise:** an Owner, or a custom role that can manage connectors, does the same.
- **Free:** one custom connector.

**Connect.** In your default browser, sign out of every other Salesforce org and sign in to this one: the connector signs in through that browser, and an open session for another org can connect the wrong one. Then, in **Customize > Connectors**, select **Connect** next to the connector and approve the access. On Team and Enterprise every member connects with their own Salesforce login, and Claude sees only what that login can see.

**If Connect approves in Salesforce but claude.ai says the connection stopped working,** open Setup, **Login History**, and look for "Missing Consumer Key Parameter". That means the app still requires a secret: turn **Require secret for Web Server Flow** off on the External Client App (in metadata, `isConsumerSecretOptional` true), then connect again.

**Turn it on in each chat** where you want it, from the **+** menu, **Connectors**.

**Asking before a write.** Claude asks you in the conversation before every change, whatever you set here. claude.ai can ask again for each call the connector makes, and that is yours to set:

- **The safe setting is to ask.** The connector's write tool covers deletes too. The Flow Tool Kit skills never delete from chat, but the tool could.
- **One form is one write for every record:** the form, each page and each section, one at a time. A form with several pages can be 20 or more. While the tool is set to ask, claude.ai may show a permission card for each one, and you answer them.
- **To allow the writes while you build,** on Team and Enterprise an Owner does two things: in **Organization settings > Capabilities > Tool approvals**, turns on the switch that allows **Always allow** for connector tools; and in **Organization settings > Connectors**, opens the connector's **Tools** and sets its write tool (Dispatch) to **Always allow**. You may also have a setting of your own for the connector, in **Customize > Connectors**. <!-- partner-clean: allow R4 (the name of a claude.ai settings page) -->
- **If a write keeps asking after you allowed it, open a new chat.**
- **Set the write tool back to ask when you are done.**

A permission card is always yours to answer. Claude never answers one for you and never looks for a way around one.

**What your Salesforce user needs.** Chat works with your own Salesforce permissions, no more. [Your own access](#3-get-the-org-ready) lists them by job. When your org refuses something, Claude stops, tells you what is there and what is missing, and goes on only when you say so.

### What works in chat

Everything up to a finished form. With the connector on, chat:

- maps what the org already has, audits where fields are used and reads an existing Form Template;
- asks where each answer goes. No form is created while a question has no field: chat creates the field, uses one of Form Submission's generic fields, or waits while you add it (by hand, or in Claude Code);
- builds the form record by record, and compares each one with the design as it is sent: it says the form is built only when every record matched, and says so first when one differs or was not compared. `plan.json` holds your form from the first record, so the next build updates that form;
- gives access, as separate questions: to the new fields, in a permission set of its own for that form, under a name and a label your org does not have yet; to a flow or an Apex class, in that set, saying who has it; and that set to the people you name, saying what it opens;
- gives people a permission set your org has already for this form, when it opens this form's own fields and nothing else. Claude reads all of it first, says it did not make it in this conversation, asks, reads it again after your yes, and changes nothing in it. Any other set it leaves to you in Setup, and says why;
- adds a choice to a list of your own, one at a time, on an object without record types;
- plans the flows the form needs and writes each one out, for you to build in Flow Builder or for Claude Code to deploy;
- writes the form's emails, creates each email template in your org and names it on the form, as two questions. It never turns sending on: you do, on the Form Template, when you are ready. It cannot check who your org sends from, so it sends no test email, and the answers filled into the email are not shown: check the Default Workflow User and Deliverability in Setup, and submit the form once yourself.

**Each change is its own question, and the question names your org.** Nothing is deleted. Chat reads first whether your org has a namespace, and uses the names your org has. A request the org or the connector refuses is a stop: you hear what is in your org and what is missing.

**What our tests covered**, in a scratch org through the Headless 360 connector: the form, its page and sections; fields of the kinds Text, Picklist, Multi-select picklist, Long text, Number, Currency, Percent, Date, Date and time, Email, Phone, URL and Checkbox; a choice added to a field's own list; a permission set with access to a field; access to a draft flow and to an Apex class; one person given a set; and an email template created and named on the form (nothing was sent, so no filled-in email was seen).

**Not from chat yet**, until each has passed its own test. Claude says so plainly, and how it gets done:

| Not from chat yet | How it gets done |
| :- | :- |
| Saving a flow in your org, even as a draft | You, in Flow Builder, from the plan chat writes, or Claude Code |
| Turning a flow on | You, in Flow Builder, or Claude Code |
| Turning a form's emails on (Send Confirmation Email, Send Save Progress Email, Recipients, Attach PDF) | You, on the Form Template, or Claude Code |
| A new rich text field | You, in Setup, or Claude Code |
| A new time field | You, in Setup, or Claude Code. A formula, lookup, roll-up, location, encrypted or auto number field too |
| Anything for people who are not signed in (a site's guest user) | You, in Setup, with the steps chat gives you |
| A change in a permission set that is inside a group | You, in Setup |
| A choice added to a field whose object has record types | You, in Setup, or Claude Code. A standard field or a package's field too |
| A choice in a global value set | Someone who can see every field that uses it, in Setup, or Claude Code |
| A change to a permission set Claude did not make | You, in Setup, or Claude Code |
| Requiring permission to run a flow | You, in Flow Builder with the steps chat gives you, or Claude Code |
| A guest sharing rule | You, in Setup with the steps chat gives you, or Claude Code |
| A test email | You, by submitting the form yourself, or Claude Code |
| A new reusable form component | You, through Form Builder's **Import**. On the form its questions are there already |

**A deploy needs Claude Code:** metadata components, Form Labels, custom components, Apex and site pages. Chat gives you `plan.json` and `flow-tool-kit.json`, which build there without changes. [Where each skill runs](README.md#where-each-skill-runs) has it skill by skill.

Chat has no browser, so check the form in **Preview Form** before you share it.

### Links and whole accounts in chat

**Form links in chat.** Chat cannot open a form from its link, whatever the builder: FormAssembly, Google Forms, Microsoft Forms, Jotform and the rest. Open the form in your browser, choose **Save Page As**, **Web Page, HTML only**, and attach the file, or paste a copy of its questions and choices. Claude asks for that straight away. If claude.ai shows a **Choose a browser for Claude** card instead, choose **Continue without a browser** and attach the saved form. Claude Code reads a public link itself.

**A whole FormAssembly account** is captured in Claude Code only, on your computer or on the web. Chat reads one saved form at a time, and never needs your FormAssembly token.

### In Claude Code

1. **Install the Salesforce CLI** (needs Node.js), then check it:

   ```bash
   npm install --global @salesforce/cli
   sf --version
   ```

   Salesforce also publishes installers for macOS and Windows on its Salesforce CLI page.

2. **Sign in to the org** in a browser. Give each org a short alias you will recognize:

   ```bash
   # Developer Edition or production
   sf org login web --alias riverbend-dev

   # Sandbox
   sf org login web --alias riverbend-uat --instance-url https://test.salesforce.com
   ```

   If the org blocks the shared login page, use its My Domain address instead, for example `--instance-url https://<your-domain>--<sandbox-name>.sandbox.my.salesforce.com`. A scratch org you create with `sf org create scratch` is signed in already.

3. **Make it the default org for your project folder.** Claude Code works in a Salesforce DX project folder, the kind the CLI makes. If you have none yet, make one, then set the org inside it:

   ```bash
   sf template generate project --name riverbend-forms
   cd riverbend-forms
   sf config set target-org riverbend-uat
   ```

   Claude uses that org in this folder unless you name another. `sf org list` shows every org you are signed in to.

4. **Start Claude Code in that folder** and ask for anything that needs the org (step 4 has a first prompt). The first time, Claude reads the org and saves what it learns, such as your Flow Tool Kit edition and who fills in your forms, in `flow-tool-kit.json` in the folder, keyed by the org's Id. It never asks those questions again for that org.

Working in Claude Code on the web? A cloud session has no browser for the sign-in. Follow [Claude Code on the web](README.md#claude-code-on-the-web) to sign in from an environment variable instead.

### Which org to use

| Org | Use it for |
| :- | :- |
| Developer Edition | Your own practice org: free, and nothing in it belongs to a client |
| Scratch org | Short-lived orgs for trying a build from scratch, if you already use a Dev Hub |
| Sandbox | Real client work: build and review here, with the client's own objects and data model |
| Production | Anything, after you say yes to a question that names the org and says production |

Claude never blocks an org because of what kind it is. Where you have the choice, design and review in a sandbox: a draft is rebuilt many times during a review, and real people see what is in production.

### Never paste a login

Claude never asks you for a login in a conversation, and never needs one there: no password, security token, session id, consumer key or secret, FormAssembly token, or Salesforce auth URL (what `sf org display --verbose` prints). An auth URL signs in as you until it is revoked. Chat reaches your org through the connector above; everything else is built in Claude Code, signed in on your own computer or from a secret you stored in your cloud environment's settings. If any reply offers to take one, decline it and tell us.

Pasted one by mistake? Revoke it at once: in Salesforce Setup, open your user's detail page, find **OAuth Connected Apps** and select **Revoke** beside the app it came from (Salesforce CLI for an auth URL). Change a password; delete a FormAssembly token in FormAssembly.

### Smaller gaps in chat

Two smaller gaps in chat: the skills do not read flows, Lightning pages or site pages through a connector, so the map of where each form is used covers Form Templates and components only (Claude says so); and a new reusable form component goes in through Form Builder's **Import** button, one at a time. Claude Code adds them for you.

## 3. Get the org ready

Check these once per org, before your first build.

**Flow Tool Kit installed.** Version **5.3 or later** to build, and the current release (**5.4.0.2**) to get everything the skills use, such as the template logo settings. To see your version, open **Setup > Installed Packages**. To install or upgrade, follow [Installation](https://common-unite.gitbook.io/flow-tool-kit-or-form-and-table-builder/getting-started/installation), installing for Admins Only. The free and paid editions both work. Claude asks once per org which one you have, because it changes how forms save their answers.

**Permission sets.** Installing the package assigns none, so assign them yourself ([Permission sets](https://common-unite.gitbook.io/flow-tool-kit-or-form-and-table-builder/getting-started/permission-sets)):

| Permission set | Who gets it |
| :- | :- |
| Form Builder (Administrator) | You, and anyone who builds forms with Claude. It covers everything the skills create, and without it Form Builder hides its Save and Reset Form Cache buttons |
| Form Builder (Manager) | Builders who should change only the components they manage |
| Form (Flow User) | Everyone who fills in a form: staff, portal users and the site guest user |

**Your own access.** What the skills need from your Salesforce user:

| To | You need |
| :- | :- |
| Read the org (any surface) | API Enabled, and View Setup and Configuration |
| Build draft forms as records, from chat (after your yes) or Claude Code | Form Builder (Administrator) |
| Create fields and a permission set for them from chat | Customize Application, and Manage Profiles and Permission Sets. Salesforce's connector says a permission set also needs something your org may not include: if it is refused, Claude stops and says so |
| Give access to a flow or an Apex class from chat | Manage Profiles and Permission Sets, or Modify All Data |
| Give someone a permission set from chat | Assign Permission Sets |
| Deploy from Claude Code (fields, flows, components, email templates, sites) | Modify Metadata Through Metadata API Functions and Customize Application, plus Author Apex for Apex and Manage Flow for flows. In practice, System Administrator in a sandbox or Developer Edition |
| Set up a chat connector | System Administrator, to turn on the server and create the External Client App |

## 4. Your first five-minute win

Start with a prompt that needs no org at all. In Claude Code or a chat with the plugin installed:

> Design a two-page volunteer sign-up form for a community garden with Flow Tool Kit: contact details, availability and a photo release. Show me the review canvas.

**What you see:** Claude states a short plan and the assumptions it made (for example the paid edition and a public site form), asks only what it cannot guess, and draws the form as a review canvas: both pages at desktop and phone width, with every field, its type and where it would save in Salesforce. Comment on the canvas to change it. Without the Design feature on your claude.ai account, you get a plain review page instead. The design is saved as `plan.json`, the file every later build step reads.

Then prove the org connection:

> Catalog the Flow Tool Kit components and Form Templates in my org.

**What you see:** a few lines with the counts (Form Components and Form Templates), the components that new forms could reuse, and anything that needs attention, such as a template section pointing at a component that no longer exists. The full map is saved as `catalog.md` in an `ftk-catalog` folder. If Claude says no org is connected, go back to step 2.

### Optional: let Claude read the Flow Tool Kit docs

Our published docs have their own docs server. Connect it once, and Claude searches and reads them in your conversation, then answers with a link to the page. It is public, so there is no sign-in, and it never touches your Salesforce org.

The address (on any docs page, the menu next to **Copy page** copies it too):

```text
https://common-unite.gitbook.io/flow-tool-kit-or-form-and-table-builder/~gitbook/mcp
```

**In claude.ai (web or the desktop app):**

1. Open **Customize > Connectors**. In some versions of the desktop app it is **Plugins** in the left sidebar, then **Connectors**.
2. Select **Add**, then **Add custom connector**.
3. Name it `Flow Tool Kit Docs`, paste the address and select **Continue**. Choose **No sign-in** if it asks, leave headers blank, and select **Add**.
4. Open the connector and set its three read-only tools, **Search documentation**, **Get page content** and **Ask a question**, to **Always allow**, so Claude doesn't ask on every search. Leave the fourth set to ask: it sends us feedback about a page.
5. Start a new chat and turn the connector on from the **+** menu, **Connectors**.

On Team and Enterprise an Owner adds it once for everyone, in **Organization settings > Connectors**. On Free you have one custom connector in all: keep it for your Salesforce org.

**In Claude Code,** run this in your shell, then start a new session:

```bash
claude mcp add --transport http --scope user flow-tool-kit-docs https://common-unite.gitbook.io/flow-tool-kit-or-form-and-table-builder/~gitbook/mcp
```

**Check it:** ask "How do I pre-fill a site form from the page record?" The answer links to the page in our docs it came from.

### Where to go next

- Ask for a real form in plain words, for example "Convert this FormAssembly form to Flow Tool Kit" with a link or a PDF. [ftk-start](skills/ftk-start.md) is the front door: it picks the skills and runs them in order.
- Watch a whole conversion: [End-to-end walkthrough](walkthroughs/end-to-end.md).
- Read the source of a form: [form-migrate](skills/form-migrate.md).
- Design and review: [form-design](skills/form-design.md), optionally after [brand-kit](skills/brand-kit.md).
- Build: [build-template](skills/build-template.md), then [new-mapping-flow](skills/new-mapping-flow.md) to save answers to records.
- Open a form to the public safely: [flow-access-fix](skills/flow-access-fix.md) and [sf-guest-audit](skills/sf-guest-audit.md).
- Every skill: [the skill list](README.md#every-skill).

## Working with several client orgs

Consultants keep many orgs signed in at once. Set each surface up so every piece of work points at exactly one org.

**Claude Code with the Salesforce CLI** (the cleanest setup):

- One Salesforce DX project folder (or repository) per client.
- One alias per org, named for the client and the org type: `riverbend-dev`, `riverbend-uat`, `riverbend-prod`.
- In each client's folder, `sf config set target-org riverbend-uat` makes that sandbox the default there. It is saved in the folder, so the next client's folder keeps its own.
- `flow-tool-kit.json` in each folder holds that client's org answers, keyed by org Id, so nothing carries over from one client to another.
- To touch another org of the same client, name it: "map the forms in riverbend-prod". Claude adds `--target-org` for that one request.

**Claude Code with a connector instead of the CLI:** a client's repository can carry its own connection in a `.mcp.json` file at its root, and Claude Code offers it only in that project:

```json
{
  "mcpServers": {
    "riverbend-uat": {
      "type": "http",
      "url": "https://api.salesforce.com/platform/mcp/v1/d/riverbend--uat/sandbox/platform/headless-360",
      "oauth": { "clientId": "<Consumer Key of the External Client App in that org>", "callbackPort": 8080 }
    }
  }
}
```

Add `http://localhost:8080/callback` as a second callback URL on that External Client App. Claude Code asks you once to approve the project's server, and you sign in with `/mcp`. <!-- partner-clean: allow R7 (Claude Code's own OAuth callback address) --> The sign-in is stored in your system's secure credential store, separately for each server address, never in the file. Put only the Consumer Key in the file: never a client secret or a token. Connectors you added in claude.ai also appear in Claude Code, so turn off the other clients' connectors for this project in `/mcp`.

**claude.ai chat:** claude.ai turns connectors on per chat, not per Project. So:

- Add one connector per org, each with its own My Domain address and its own External Client App, and a name that says which org it is: `Riverbend UAT`, `Lakeside Dev`.
- In each chat, turn on only the connector for the org you are working in.
- Keep one claude.ai Project per client, and name the connector in the Project's instructions ("use only the Riverbend UAT connector"). You do not need to keep any file there: each form's design canvas carries its plan and the org's settings, so to pick a form up in a new chat, paste its canvas link and say what you want. A `flow-tool-kit.json` you already keep in the Project is still read, and the newer answers win. Ask for the files whenever you want them.
- On Team, ask your Owner to add each client's connector. Every member sees it, but only people with a login in that client's org can connect.

Claude saves each org's catalog and answers under the org's Id and never reuses one org's catalog for another, so a connector pointed at the wrong org shows up at once as a different org name and Id.

## Keep your sessions lean

Everything a session has loaded goes with every message: each connector's list of tools, each plugin's list of skills, and your instructions. The less a session carries, the more room it has for your form. The rule is simple: load only what the project in front of you uses.

**In Claude Code, per project**

- **Connectors and MCP servers:** run `/mcp`, select a server this project does not use, and turn it off. Claude Code remembers that for this project only and shows it as disabled for this project; turn it back on in `/mcp` any time. Connectors you added in claude.ai appear here too.
- **The org connection:** keep each client's connection in that project's `.mcp.json` (see [Working with several client orgs](#working-with-several-client-orgs)) rather than adding it for every project.
- **Plugins:** in the project folder, `claude plugin disable <plugin>@<marketplace> --scope local` turns a plugin off for you in this project only. It is saved in the project's `.claude/settings.local.json`, so your other projects keep it.
- **Flow Tool Kit itself:** if you use it only in some folders, install it per project instead of for every project (the plain install in step 1 is for every project): in the project folder, `claude plugin install flow-tool-kit@common-unite --scope project` (shared with everyone who works in that repository) or `--scope local` (only you).
- **See what a session carries:** `/context` shows it by category, with suggestions.
- **One form, one session:** start a fresh session for each new form.

**In claude.ai chat and Cowork**

- **Per chat:** in a Flow Tool Kit chat, turn on only the Salesforce connector for the org you are working in (**+**, then **Connectors**, then each connector's toggle). Every connector that is on sends its whole tool list with every message.
- **Account level:** remove connectors you never use in **Customize > Connectors** (on Team and Enterprise, an Owner removes shared ones in **Organization settings > Connectors**).
