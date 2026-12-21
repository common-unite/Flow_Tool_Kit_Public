# Release 5.10

{% hint style="info" %}
**Install or upgrade:** get the latest release from the [Common-Unite install page](https://install.common-unite.com/products).

**Questions?** Ask in our [Slack community](https://common-unite.my.site.com/slack), or book a spot in our [daily office hours](https://calendly.com/common-unite/daily-office-hours).
{% endhint %}

## New features

### Pre-fill a site form from the link or from the record on the page

{% embed url="https://vimeo.com/1256070645" %}

A form placed on an Experience Cloud page (Aura or LWR) can now fill a field from the page's link or from the record the page shows, with no Flow. In **Assign Pre-fill Values** on **Form (Dynamic Component)**, each field has a **Value source**:

- **Fixed value**: the value you enter, as before.
- **URL parameter**: a value from the page's link. Pick a parameter from the list or type your own name.
- **Page record Id**: the Id of the record the page shows, for a lookup or text field.

Put an "Ask a question" Case form on your Account page, map **Account ID** to **Page record Id**, and every question arrives linked to the right account. One form can now serve many pages.

A form on another object's page now creates a new record. Before, a Case form on an Account page tried to open the account as a Case and showed an error. Now it opens blank and saves a new Case. A form on its own object's page still edits that record.

The pre-fill values you already set stay as fixed values.

Learn more: [Form Components System: Pre-fill Values](../form-configuration/form-components-system.md#pre-fill-values).

### Advanced Picklist for long picklists

{% embed url="https://vimeo.com/1254715207" %}

A single picklist has a new display type, **Advanced Picklist**: a searchable list with optional icons and groups, where the person types to filter the list. It suits long lists such as countries. Typing "ger" narrows a 250-country list to the few that match.

- Typing filters the list by label, description and group name. When nothing matches, the list says "No matches".
- A required Advanced Picklist that is empty shows "Complete this field." and stops Submit or Next, like every other field.
- On a dependent picklist (a State or Province that depends on Country) the list shows only the values for the Country chosen, and the box is read-only until a Country with values is chosen.
- **Customize Advanced Picklist** gives each value an icon and a group. Values with the same group appear under one heading; type or paste the group name on each value. 
- Screen readers hear the label, the number of matches as the person types, the highlighted option and the error.
- On a tablet or phone, the list opens above the box when the on-screen keyboard leaves too little room below it.
- When a required Advanced Picklist is left empty, Next or Submit moves to the field with its list closed, so the "Complete this field." message stays in view.
- In **Customize Advanced Picklist**, clearing a value's icon name and saving removes the icon.

Also new: every picklist display type (radio, radio buttons, separated, icon, survey and path buttons, Visual Picker, and the multiselect checkbox, badge and combobox types) is now offered on a dependent picklist, and each shows only the values for the controlling value chosen.

It works in Lightning pages, Flow, the embedded form page, and Aura and LWR sites, for anyone building forms in the Form Builder.

Learn more: [Field Type Settings: Advanced Picklist](../form-configuration/field-type-settings.md#advanced-picklist).

### Site Design Block: a Text type for long text, as paragraphs, an accordion or tabs

{% embed url="https://vimeo.com/1256068545" %}

Form (Design Block) has a new **Text** type for long, formatted text such as a program description, eligibility, what a fund pays for and how to apply. The words can be typed in, or pulled from the page's record with **Insert Field**, so one page serves every record and the text is kept on the record where staff already edit it.

A Text block holds a list of items, each with a **Title** and a **Body**. Under **Items**, **Display** shows the same items one of three ways:

- **Text:** each body as paragraphs under its title. **Columns** (1 to 4) puts the items side by side.
- **Accordion:** each item is a row a visitor opens. **Behaviour** is **Single** (one row open at a time) or **Multiple** (as many open as a visitor wants), and **Open on Load** on an item starts it open. **Borders** is **All** (a line above, between and below the rows), **Dividers** (lines between the rows only) or **None**.
- **Tabs:** each item is a tab, using the standard Salesforce tabs; tabs that do not fit go into a **More** menu on a phone.

**Columns** is for the Text display only; Accordion and Tabs always run their text full width. Columns step down on a narrow block: four to two at tablet width, any number to one on a phone.

Each Body has the usual rich text toolbar with lists, indents, alignment and headings. A field such as a Rich Text Area keeps its own formatting when merged.

A plain Long Text Area or Text Area field keeps the lines it was typed on. A Text block has no **Hover** in its **Motion** pane, since moving paragraphs under the pointer looks broken on reading copy; **Entrance** still works.

**Empty items are left off.** On the live page, an item whose body comes out empty for the record (a blank field, or a field the visitor cannot read) is not shown: no empty tab, no empty accordion row, no gap. A body that mixes typed text with one blank field still shows. If every item is empty, the whole block is left off, heading included, and it takes no space on the page, the same as a block its visibility rule hides. Experience Builder always shows every item, an empty one dimmed, so you can still edit it.

**Guests** see only the fields the site's guest access lets them read; nothing runs in system mode. To show a field to guests, grant read on it in the guest's permission set and share the records with the guest user.

Learn more: [Styling Design Blocks: Show long text from the record](../experience-cloud/styling-design-blocks.md#show-long-text-from-the-record-paragraphs-an-accordion-or-tabs).

### Site Design Block: a Heading type for simple section titles

{% embed url="https://vimeo.com/1256069625" %}

Form (Design Block) has a **Heading** type again, for the most common thing a page needs: a title for a section, with a line of support text around it. Until now a section title had to be built from another block, such as a Callout or the divider, with settings that did not fit the job.

Pick **Heading** in the block's type picker and it opens on a left-aligned title with sample text. It has:

- **Eyebrow, Title and Subtitle.** Each is optional; an empty one is left out with no gap. For paragraphs, put a Text block under the Heading.
- **Heading Level:** H2 for a section title (the default), H1 for the page's own title, H3 for a smaller title inside a section. It sets both the heading tag, which screen readers and search engines read, and the size.
- **Number:** type a number to lead the title, such as 01 for the first step. It is as tall as the title at H1, H2 or H3, and has its own **Number Color**.
- **Side Rule:** a switch for a coloured line down the left of the block, with its own colour. It uses the Border pane's left side, so either control turns it on and off.
- **Pills:** the usual Badges, empty unless you add them, above the title or below the heading.
- **Space Below Heading** is the only space under the heading's last line, on every block type that has a heading: the title's own tag no longer adds a margin of its own, so at None the title sits on the block's bottom padding. Blocks whose heading ends on its title, with no subtitle, sit 10 to 20px tighter under the title than before.
- The usual background colour, border, width, spacing, entrance motion and visibility settings. A Heading takes a colour behind it, not a photo, gradient or texture, and it has no buttons or footnote.

**Next Design** cycles three starting points: a plain title, a numbered title, and a title with the Side Rule and pills.

A Heading block placed on a page in an earlier version still looks the same. If it held buttons or a footnote, those no longer show, because the Heading no longer offers them.

Learn more: [Styling Design Blocks: Give a section a simple title](../experience-cloud/styling-design-blocks.md#give-a-section-a-simple-title).

### Site Design Block: Heading Level on every block with a title

{% embed url="https://vimeo.com/1256068883" %}

**Heading Level** (H1, H2 or H3), added with the Heading block, is now in the **Heading** pane of every Form (Design Block) type that has a title: Hero, Text, Cards, Steps, Callout, Facts, Timeline, Pricing, Table, Pills, Image, Gallery and Carousel, plus any Call to Action block already on a page.

- **H1** is the page's own title. Use one per page.
- **H2** is a section title, the default for every block except the Hero.
- **H3** is a smaller title inside a section.

It sets both the heading tag, which screen readers and search engines read, and the size. So any block can now carry the page title, and a block inside a section can step down to H3 so the page outline reads correctly.

**Each block keeps its tag.** A block keeps the tag it drew before until you choose another: a Hero's title stays H1, a Hero whose header sits above its two columns stays H2, and every other block stays H2.

**H1 titles are larger.** An H1 now stands as far above an H2 as an H2 stands above an H3, so the page title reads as the page title. This includes every Hero title already on a page. H2 and H3 keep their sizes.

| Level | Wide screen, before | Wide screen, now | Narrow column, before | Narrow column, now |
|---|---|---|---|---|
| H1 | 42px | 53px | 32px | 36px |
| H2 | 40px | 40px | 28px | 28px |
| H3 | 30px | 30px | 22px | 22px |

A site theme that sets `--ftk-site-h1-size` keeps its own size.

**Image captions take the level too.** An **Image** block's title is its heading at every **Caption Style**: below the photo, over it, or above it with No caption. In a caption the title stays caption-sized: H2 (the default) keeps the 16px it had, H1 is 21px and H3 is 14px. Screen readers now read a caption's title as a heading.

A **Quote** has no title, so it has no Heading Level.

A highlighted phrase in a title now also shows at H3.

Learn more: [Styling Design Blocks: Set a title's heading level](../experience-cloud/styling-design-blocks.md#set-a-titles-heading-level).

### Design Block: pick the object once, then insert fields from a list

{% embed url="https://vimeo.com/1256069174" %}

A Form (Design Block) now has an optional **Object** setting in Experience Builder, just below **Next Design**, listing every object you can read, each with its API name, the same list as the block's Visibility rule. Pick the object the page shows, such as **Contact**, and every rich text box in the block gets **Insert Field**: click it, pick a field, and the merge field goes in at the cursor in the right format, such as `{{$currency.AnnualRevenue}}`. Before, merge fields in Experience Builder had to be typed from memory, and a typo showed nothing on the live page.

Each field in the list shows its label, with its API name and type under it. Insert Field also follows lookups. Click a lookup, such as Account on a Contact, to list the account's fields, and keep going up to four lookups deep: `{{Account.Name}}`, `{{Account.Parent.Name}}`, up to `{{Account.Parent.Parent.Parent.Name}}`. The path shows above the list, and a search finds a field in any lookup you have opened. Owner and other lookups that can point at more than one object are not opened.

The object is the block's Visibility rule object: set it in either place and it shows in both. The record still comes from the page (Record Id, or `?recordId=` in the address). If the page's record is another object, Experience Builder shows a grey line on the block naming both; visitors never see it.

When a block already has visibility conditions, choosing another Object shows a warning under the Object box first, saying how many conditions will be cleared. **Change Object** sets the new object and clears them; **Cancel** keeps the old object and every condition. A block with no conditions changes object at once.

Blocks you already built open with no object and work exactly as before. Blocks that already have a Visibility rule open with its object chosen and Insert Field ready.

Learn more: [Styling Design Blocks: Show the page's record in a block](../experience-cloud/styling-design-blocks.md#show-the-pages-record-in-a-block).

### Record Card: every part can take its own colour

{% embed url="https://vimeo.com/1256069262" %}

Admins can now colour the parts of a Record Card that used to follow the brand or accent colour, without moving the buttons:

- **Badge Color** and **Badge Text Color** for a card's badge, next to Badge Style. A red "Payment held" badge is now possible.
- **Background Color** and **Font Color** for one tag, under the tag's **Overrides for this one**, as a button has. Every badge on a Design Block gets the same two settings.
- **Bar Color** on a Progress card (the track is a faint shade of it), **Tile Color** on a Countdown, **Strip Color** on a Strip, **Band Color** on a Header Band and **Avatar Color** on Icon Lead and Centered Profile cards.
- The Form Builder's card editor is tidier: Card Type and Card Style sit side by side; the image is shown once, full width, with Image Override Field under it and Image Height beside a Framed Image toggle (its label above the switch) under that; and the Corner Tag has its own group apart from the Badge.

When only a background is set, the text turns white or navy to stay readable; a text colour you choose wins. The badge styles (Neutral, Brand, Accent, Outline) are unchanged, and cards you already have look the same until you choose a colour.

One visible change: **Card Background** with an opacity under 100 is now a solid tint over white, so a yellow card at 40% is pale yellow whatever is behind it. Before, the section behind showed through. Existing cards with opacity under 100 on a non-white background turn lighter. The same applies to the card styles of the Cards, Facts, Table and Pricing blocks.

Learn more: [Record Cards: Colors](../form-configuration/record-cards.md#colors).

### Record Card: the Date Tile's badge top can have its own colour

{% embed url="https://vimeo.com/1256068671" %}

A Date Tile card has two new settings, in the Card group of the Form Builder's card editor and under Options in a Design Block: **Badge Color** and **Badge Text Color**, each with an opacity. They colour only the band at the top of the date badge, where the month is shown. Before, that band always took the brand or accent colour, the same as the card's buttons, so a design with a yellow badge over blue buttons could not be built.

Set Badge Color and the band takes it on the plain tile and on a tile over a photo, in the Form Builder preview, on a Form Template page and in a Design Block on a site. The buttons, pills and corner tag keep their own colours. Leave the text colour empty and the month turns dark or white to read on the band; set it to choose the exact colour.

Cards you already have are unchanged: with both settings empty the band follows the brand or accent colour as before.

Learn more: [Record Cards: Colors](../form-configuration/record-cards.md#colors).

### Flow Tool Kit: Builder Request, one action that builds and reads forms

A new action, **Flow Tool Kit: Builder Request** (category Flow Tool Kit: Builder), builds and reads Flow Tool Kit forms in one call. It is for Claude chat, which calls it through the Salesforce connector, not for Flow. Chat used to need 10 to 40 separate calls per step and had to undo the default page and section a new template gets.

It has these operations, each chosen with the `operation` input:

- **createFormTemplate** creates a new Form Template with exactly the pages and sections sent, in the shape Form Template Export produces. No default page or section is added and the name is kept as sent.
- **createFormComponent** creates a new record Form Component, and refuses one whose name is already taken.
- **deployMetadataForm** deploys one metadata form from its design (see the next section).
- **ensureFormObject** sets up an object for forms when it has no Form Object yet, and never changes an existing one. It needs the Form Builder (Administrator) or Form Builder (Manager) permission set.
- **formCatalog** lists the reusable components (record components and the latest version of each metadata component), one page at a time.
- **getFormTemplate** reads a template with all its pages and sections in one call.
- **objectSchema** lists the fields, picklist values and record types of the objects given.

Building a form from a plan takes a handful of calls instead of dozens, with nothing to clean up afterwards. People with the **Form Builder (Administrator)** or **Form Builder (Manager)** permission set can run it, and every request runs with the person's own object, field and record access. For Form Templates, record Form Components and Form Objects the action only ever creates: it never changes or deletes an existing template, component or Form Object. Setting up a Form Object with **ensureFormObject** also needs one of those two permission sets.

A template exported with Form Template Export can be sent to **createFormTemplate** as it is. A request that cannot run is refused with a plain-words reason, with nothing saved, and text too long for its field is refused naming the page and section or the component and field.

Learn more: [Invocable Actions: Builder Request](../invocable-actions/builder-request.md).

### Builder Request can deploy a metadata form

The **Flow Tool Kit: Builder Request** action has an operation, **deployMetadataForm**, that deploys one metadata form (a form saved as custom metadata, as the Form Builder's Save as Metadata does) from its design through the same save the Form Builder uses. The form opens in the Form Builder like any other.

- When the design carries the name of a form that exists, that form is updated, as the Form Builder's Save does. Send the whole form; a part is removed only when it is sent marked deleted. A Form Builder (Manager) can update only the forms whose Form Managers list them; a Form Builder (Administrator) can update any form.
- Any other design is a new form: every part (the form, its sections, fields, rules and conditions) gets a fresh name, so it never overwrites a form that already exists.
- A bad design is refused before anything is deployed, with the reason: a missing or too-long label, an object with no Form Object yet, or a field that does not exist or that the running user cannot read.
- It saves one form per call. Send it on its own and call the action again for the next form.
- It returns the new form's name. The deployment finishes a few seconds later; its status shows in Setup, Deployment Status.

Claude chat can now deploy a new or changed metadata form in one call instead of building it piece by piece. People with the Form Builder (Administrator) or Form Builder (Manager) permission set can use it, and it runs as the running user.

Learn more: [Invocable Actions: Builder Request, deployMetadataForm](../invocable-actions/builder-request.md#deploymetadataform).

### Page numbers in the Form Template header and footer

A Form Template's header and footer components can now show the page the respondent is on. `{{$Page.Number}}`, `{{$Page.Count}}` and any page field, such as `{{$Page.FlowToolKit__Page_Label__c}}`, used to print blank there; a header line like `Page {{$Page.Number}} of {{$Page.Count}}: {{$Page.FlowToolKit__Page_Label__c}}` now reads "Page 2 of 3: Team lead experience". The numbers count only the pages the respondent can see, and they recount when page conditional logic hides or shows a page, the same way they already did in page and section text.

On the review screen the page label is the review screen's label and the page number is blank; on the payment step and the Stage Mode overview all page values are blank. A form shown in a modal that uses the template's name and subtitle in place of the header component gets the same page values in its subtitle.

The Form Template record page's Pages tab now shows just the list of pages, without the "Form Page Configuration" header above it.

Learn more: [Template Page Section Merge Fields: Page Number and Page Count](../form-template-framework/template-page-section-merge-fields.md#page-number-and-page-count).

### Four catalog templates now sign with a printed name, the date and a signature

{% embed url="https://vimeo.com/1255542324" %}

Four templates in Explore Templates closed with a typed name only: Expense Reimbursement (its declaration), Volunteer Shift Signup (its waiver), Award Nomination (Confirm and send) and Space or Plot Rental Request (the rules). Every other catalog template that asks for a signature takes three things, and a typed name alone is not a signature.

Now each of the four signs like the rest of the catalog: a printed name, the date and a signature drawn on the signature pad, all three required, in that order, in the same section as before. The descriptions in Explore Templates say so. A form you already made from one of these four templates keeps its typed name; press **Use Template** on the template again for a fresh copy with the new signing.

### Form Builder: the option windows open in seconds on long picklists

{% embed url="https://vimeo.com/1255540912" %}

**Faster option windows.** On a long picklist, such as a Country field with 249 values, Customize Advanced Picklist and Customize Visual Picker took 10 to 30 seconds to open, and the page froze while you waited. Now they open in one to two seconds. Each row shows its icon and the icon's name in a single box, and the full icon picker, with its Icon Type and Icon boxes, opens on the row you click or tab into, with its icon list already open.

**Pages with many searchable lists load faster.** A searchable list (the Advanced Picklist on a form, the multi-select Combobox and the pickers in the Form Builder) now gets its options when you open it, not when the page loads.

**Lists that are meant to be sorted are now sorted A to Z.** Some pickers in the Form Builder and in the Flow Builder property editors were meant to sort their options but never did. They now sort A to Z: the icon types, the flow variable and record pickers, the field pickers and the screen flow picker. Options are sorted by group, then by label, ignoring case, with numbers in number order ("Item 2" before "Item 10"). A blank or "-- Not Set --" choice stays at the top. Lists that never asked to be sorted, such as an Advanced Picklist on a form, keep the order the admin set.

## Bug fixes

### Form Builder loads when a Form Object points at a newer Salesforce object

Form Builder no longer fails to open with "Form Builder Wrapper Error" when one of your Form Objects points at an object Salesforce added in a recent release, such as the Grantmaking object **Funding Award Requirement Section** (FundingAwardRqmtSection). Since 5.8, one Form Object on a newer object stopped Form Builder opening for everyone in the org.

The package's Apex now runs at Salesforce API version 66.0 (Spring '26), so Form Builder can read objects Salesforce added up to that release. If a Form Object points at an object newer still, Form Builder skips that one Form Object and lists all the others, instead of failing to load.

### A clear message for an object newer than the package, everywhere

When something in Flow Tool Kit is pointed at an object Salesforce added after the package's API version (66.0, Spring '26), it now says so in plain words and names the object, instead of showing Salesforce's raw "is not api accessible" error.

Form Builder already skips a Form Object on such an object, as described above. The same clear message now comes from:

- **Importing a Form Component** from its JSON (the Import button, or `FormComponentImport.createRecordComponent`).
- **Builder Requests from Claude chat**: setting up an object for forms (`ensureFormObject`) and listing an object's fields (`objectSchema`). Both now refuse with the code `NOT_FOUND`, as they do for an object that does not exist, rather than `FAILED`. When `objectSchema` is given several objects, it names every object it cannot read, instead of stopping at the first newer one.

The raw error did not say which object was the problem or why. An object that does not exist still gets the same message as before.

### Form (Dynamic) keeps working when a visitor moves around your site

{% embed url="https://vimeo.com/1256069133" %}

A **Form (Dynamic Component)** now keeps working however many pages a visitor moves through on an Experience Cloud site.

**Fixed: "Oops! No object assigned" after moving to another page.** A Form (Dynamic) placed in a site's theme, such as an "Ask a question" button in the header, worked on the first page. On an Aura site, the problem started when the visitor moved between pages that use different theme layouts, such as a home page with its own layout and a record page. From then on it showed **Oops! No object assigned** in place of the button on every page, although its object was set. The button and its form now work on every page.

**Fixed: a form that edits the page's own record going blank.** On an LWR site, an Account form on an Account page went blank when the site moved to another Account without a reload, for example with the browser's Back button. It now shows the new account, ready to edit.

Your Form (Dynamic) settings stay as they are.

### Form (Dynamic): a form that moves to another record starts fresh on it

{% embed url="https://vimeo.com/1256314132" %}

A **Form (Dynamic)** that edits the page's own record stays on the page when an LWR site moves to another record without reloading (a link inside the site, or the browser's Back button). On a Page Section record page, the form went blank after such a move: it kept the first section's loaded state, so it never read the second section, and nothing showed until the page was reloaded.

Now every move to another record goes through the same reset. The form forgets what it held for the record before, including the answers it was about to save or prefill, then loads the next record and shows it, ready to edit. A Page Section form that saves as you type still does not reload when its own save comes back.

### A Form (Dynamic) answer typed and sent at once is saved

{% embed url="https://vimeo.com/1256069446" %}

When a person typed into a Form (Dynamic) or Form (Component) form and pressed Send (or Save) within about a fifth of a second of the last key, the record was saved without what they had just typed. The answer still showed on the form, and a required question passed its check, but the saved field was blank or kept only the letters typed before the pause. Nobody was told. It happened on Lightning pages and on Experience Cloud sites, signed in and as a site guest, whether or not the form uses pre-fill values, and a fast typist or an automated test could hit it.

Now Send first takes in the change still on its way from the form, so the record saves exactly what is on the screen.

### Form (Dynamic): a Button window opens its form at once

{% embed url="https://vimeo.com/1256073340" %}

Visitors on Experience Cloud sites no longer watch a blank window while the form loads, and a record form can be used in a button window like a metadata or JSON form.

- A Form (Dynamic) set to open in a window from a button now loads the form's setup as soon as the button shows on the page: the object's description, the new-record defaults and the form itself. When someone clicks, the window has what it needs and the fields show at once, instead of the window waiting on several server calls one after another.
- Buttons that open an existing record load that record (and, for a signed-in user, whether they may edit it) when the button scrolls into view, so a page with many record buttons loads nothing for the buttons nobody sees.
- Many buttons on one page that open the same form share one load.
- A form kept as Form Component records (a record form) now opens in a Form (Dynamic) window. Before, a record form saved as a later version showed "Form Load Error. Oops! Something went wrong."
- Repeater and Table row edit forms kept as Form Component records open their fields whatever their version, not only version 0.
- The record copy Flow Tool Kit keeps each time a metadata form is saved now stores each field by its API name (FirstName). Copies saved before this release stored the field's full path (Contact.Name.FirstName); they keep working, because forms now read both.

### Record Card: a button's own Background Color and Font Color now change the button

{% embed url="https://vimeo.com/1256068472" %}

A Record Card button's **Background Color** and **Font Color**, under "Overrides for this one" in the Edit Button window, now colour that button everywhere the card shows. Before, they were saved but did nothing on a card in a form: the Form Builder preview, a Form Template on a site page and a record page all drew the button in the card's own colours. Only a card inside a Design Block used them.

Set one or both on a button and only that button changes; the card's other buttons keep the card's colours. Leave both empty and the button follows its Style, as before. Cards you already set overrides on show their colours after the upgrade, with nothing to redo.

Learn more: [Record Cards: Colors](../form-configuration/record-cards.md#colors).

### Buttons with their own colours change on hover again

{% embed url="https://vimeo.com/1256313498" %}

A button that set its own **Background Color** in "Overrides for this one" stayed exactly the same when someone pointed at it or tabbed to it, while the buttons on their style's colours changed. Nothing told the visitor the button was there to click.

Now a button with its own Background Color turns slightly darker under the pointer, as the other buttons do; on a Record Card it also darkens on keyboard focus. Its text keeps its colour, and the darkening is held back where it would make the text harder to read. This applies to Record Card buttons, in a form or in a Design Block, and to a Design Block's own buttons.

Badges and tags are unchanged: they are not clickable, so they have no hover. A Tag Cloud pill that links out still darkens on hover, whatever its colour.

Buttons with no colours of their own look and behave as before.

### Record Card: Corner Tag Color now works inside a Design Block

{% embed url="https://vimeo.com/1256312443" %}

A Record Card placed in a Design Block on a site page offered **Corner Tag Color**, but the tag never changed: it kept the default colours, whatever was set. The same setting already worked on a card in a form.

Now the tag takes its colour, with its opacity, wherever the card draws it. Over a photo the tag is a filled chip, and its text turns dark or white to read on the colour. Elsewhere, on a Header Band or in the card's header, the tag is text in the colour.

Cards you already have are unchanged when Corner Tag Color is empty, and a card in a form looks the same as before.

### Card text reads on its own card, on light and dark sections

{% embed url="https://vimeo.com/1256317992" %}

When a card had no text colour set, its text followed the section instead of the card. A Clean or Ghost card with a white **Card Background** on a dark section showed white text on white, and a card with a dark Card Background kept its dark text. On a Record Card in a dark section, the title could stay dark on the dark section while the subtitle and description turned white.

Now card text with no colour set follows the card's own background: dark on a light card, white on a dark one, on the Cards block and on the Record Card, in light and dark sections. The Record Card's Neutral badge follows the same rule, and now also takes the card's text colour when one is set.

A colour you set is never changed: a Title Color or Text Color, and any colour in the rich text, keep exactly the colour you chose. Cards with no Card Background look as before, and a Gradient card keeps its own colours.

### Site Design Block: a site page shown inside another website's frame behaves like the live page

{% embed url="https://vimeo.com/1256316809" %}

When a site page was shown inside a frame on another website, its Site Design Blocks acted as if they were in Experience Builder. Visitors saw notes meant only for the admin, such as **Empty on this record**, blocks hidden by a visibility rule showed anyway, and entrance animations did not play.

Site Design Blocks and visibility rules now recognise Experience Builder by the address its canvas and Preview use, not by being in a frame. A framed page behaves exactly like the live page. Experience Builder still shows hidden and empty blocks so you can edit them.

A site only shows inside another website's frame when its Clickjack Protection settings allow it.

### Customize Visual Picker: clearing an icon removes it, and icon pickers start on Utility

{% embed url="https://vimeo.com/1255544029" %}

- **Removing an icon.** In Customize Visual Picker, clearing a value's icon name and saving did nothing: the old icon came back. Now clearing the icon name removes the icon on save, the same as every other icon box in the Form Builder. Typing in the icon box to search for another icon never removes the saved one; only clearing the name or picking a different icon changes it.
- **Icon type starts on Utility.** Every icon picker in the Form Builder, and the Icon field on forms, now starts on the Utility icon type when no icon is chosen yet, so you can search for an icon straight away instead of picking a type first. A chosen icon still shows its own type.

### Dependent picklists clear an answer the new controlling value does not allow

{% embed url="https://vimeo.com/1255541620" %}

Changing a controlling picklist no longer leaves an old dependent answer behind.

When a form had a dependent picklist, such as State or Province depending on Country, and someone chose United States, then Texas, then changed Country to Canada, the State list switched to Canadian provinces and showed nothing chosen, but Texas stayed in the form's answers out of sight. Salesforce then refused the save with "bad value for restricted picklist field". This happened with every display type, the standard dropdown included.

Now, when a controlling field changes, the form clears each dependent answer the new value does not allow, and keeps one it also allows. A dependent multi-select keeps the answers the new value allows. The clear carries on down the chain: a cleared State also clears a City that depends on it. When a saved or prefilled record opens with an answer that does not belong under its controlling value, the form clears that answer as it loads.

### Dependent picklists follow each record's own record type

{% embed url="https://vimeo.com/1256312087" %}

A form now checks a dependent picklist answer against the values its own record's record type offers, then against the controlling value. Before, every form on a page shared one list of allowed values, so a form for one record type could check its answer against another record type's values.

- When two forms on one page use the same object with different record types (two forms on a page, rows in a Table or Repeater, a Button window, or moving from one record to the next), a valid answer is no longer blanked, and Save no longer stores the blank.
- When a record's record type changes on the form, the form waits for that record type's values and then checks the dependent answers against them.
- A saved answer whose value has since been made inactive is kept when the record opens, and cleared only when someone changes its controlling field.
- The clearing described above still works the same way: an answer the new controlling value does not allow is cleared, and a multi-select keeps its allowed answers.

Record types are the first filter on a picklist. A Contract that allows Premium and an Amendment that does not can now sit on the same page, and the Contract's Premium stays.

### A reopened submission keeps every table and repeater row

A Form Submission opened on its record page could show only some of its saved table and repeater rows, with no error. Salesforce limits how many related rows a form can read in one go, and that limit shrinks as an org adds long text fields to Form Submission. In an org with many of them, a draft saved with 40 table rows and 20 repeater rows reopened showing 15 rows and an empty repeater. The rows were still saved; the form just did not get them.

Now every row comes back, however many there are and however many long text fields the org has. Loading takes no longer.

### Save Progress keeps a draft with many rows

With every row back on screen, Save Progress of a draft with about 50 or more table and repeater rows failed on its record page with "Additional Data: data value too large". The form kept a second copy of the rows in one long text field on the submission, which has a size limit.

Now a signed-in person's save keeps the rows once, so a draft can hold as many rows as it needs, and rows carry only the values they hold. Guests and forms embedded on another website are saved as before, with smaller rows.

An unticked box in a repeater row now saves as unticked. Before, a box ticked and saved stayed ticked after someone unticked it and saved again.

### A corrected repeater row no longer fails the conversion

When a signed-in person saved a repeater row with a value Salesforce refused, such as an email address without a domain, the refused row stayed on the submission even after they corrected it. They saw "Submitted Successfully", but the conversion stopped with an invalid email error and the submission stayed at Ready. Now a corrected row converts.

### A Table's New form keeps what was typed when the window changes size

{% embed url="https://vimeo.com/1255541939" %}

Resizing the window, or turning a phone or tablet sideways, no longer wipes an open Table form.

When someone opened a Table's New or Clone form and started typing, then the window narrowed or widened past a size step (phone, tablet, desktop), the form went blank and every answer typed so far was gone.

Now the open form keeps its answers through any resize. Each click on New or Clone still opens a fresh, blank form. A Device Size rule decides which questions show when the form loads, and keeps that choice while the person fills it in.

### A saved Repeater or Table row keeps its Yes/No "No"

{% embed url="https://vimeo.com/1255541246" %}

A Yes/No question in a Repeater or Table row (shown as radio buttons or a picklist) lost its "No" answer once the row was saved. Reopening the draft, on a record page or from a resume link, showed no choice for every row answered "No", and Submit then stopped with "Is Required" on a required Yes/No. The "No" also cleared on screen right after Save Progress.

Now a row that has been saved keeps its "No": it shows on reopen and after each save, and Submit passes. A new row, including one added after the first save, still starts with no answer, so a required Yes/No is still asked.

A guest, or a form embedded on another website, also keeps a "No" chosen in a row through Save Progress and resume.

A saved row whose Yes/No was never answered shows "No" when the draft is reopened.

### A Repeater checks every row before submit, not only the page on screen

When a Repeater held more rows than one page shows (more than its Max), Submit and Next checked only the rows on the page in front of the person. Rows on pages they never opened, or had paged past, could be submitted with required answers blank. A household form prefilled with about 60 rows went through with most names blank, and the flow that turned the rows into Contacts then failed on the missing Last Name.

Now Submit and Next also check the rows on the other pages. When one has a required answer blank, the form stays where it is, the Repeater opens the page holding the first such row, marks its blank answers and puts the cursor in the first one. Each blocked row is named by its row number, counted across every page.

Required questions in a plain question section are checked on the other pages. Questions with a show, hide or require rule, and address, matrix and custom component sections, are checked when their page is on screen, so a row is never blocked by a question nobody can see. A required checkbox that is not ticked counts as blank.

### A Repeater row typed and saved at once keeps its value

{% embed url="https://vimeo.com/1255294572" %}

When a person typed into a Repeater row and clicked Save Progress or Submit within about a quarter of a second, the row was saved without what they had just typed. The value still showed on the form, but the saved row was blank. It happened signed in and as a site guest, to a fast typist.

Now every button that saves a Form Template first takes in any Repeater row change still on its way, so the save carries exactly what is on the screen.

### Three more saves keep a Repeater row typed a moment before them

{% embed url="https://vimeo.com/1255493440" %}

Save Progress and Submit already kept a Repeater row typed just before them. Three other saves did not, and a row typed just before them was saved blank and stayed blank, even after a later Save Progress:

- In Stages Mode, clicking another step in the step indicator.
- In Review Mode, the Save button in a section's edit window.
- An autosave (Autosave Upon Change, or every 10 or 30 seconds) that ran while a row was being typed.

Now each of these saves first takes in the Repeater row still on its way, and a row typed while a save runs stays on screen and is saved by the next save. Typing never starts a save by itself: autosave still runs only on its own schedule.

A smaller fix in the same area:

- A 0 typed in a Repeater number field is saved as 0, not as blank.

### Site guests: repeater rows keep what they type

{% embed url="https://vimeo.com/1255294890" %}

On an Experience Cloud site, a guest's repeater row could save empty, with no error. The guest typed into the row, submitted, the submission saved and converted, and the row record came out with every field blank. It happened most often to the row a repeater starts with when its Minimum is 1 or more, when the guest then answered another question on the same page, below the repeater. Signed-in people were not affected.

Now a guest's save keeps the rows exactly as they are on the screen, the way a signed-in save already does. The same fix covers a form embedded on another website.

### Site visitors can submit a form whose address section starts hidden

{% embed url="https://vimeo.com/1255294002" %}

When a Form Template's only address section was hidden by a section or page rule when the form opened (a home delivery address shown only after "Ship it to your home?" is Yes, say), a site visitor who isn't logged in could not submit the form. Their first save failed with "Save Failed. You do not have access to save this submission."

Now a visitor's first save creates a new submission, and a saved submission that is resumed keeps working when a rule hides its address section. The address answers in a hidden section still save blank, as before.

### The same field in two components: hiding it in one clears it in both

When two form components on one screen ask the same question (First Name, say) and a rule in one of them hides it, the other component cleared the answer from what it sends but kept showing it in its box. At Next or Submit it could then say "First Name: Is Required" next to a box that looked filled in.

Now:

- The same field in two components: hiding it in one clears it in both. The other component's box goes blank with it, so what you see is what the form sends. A checkbox there unticks, and a Yes or No choice clears to no answer, so a required one asks again.
- When a flow hides a whole form component, its answers clear, including the same fields in other components on the screen. Moving to the next screen clears nothing.
- Hiding wins over showing. A field hidden by a rule in any form component on a screen is cleared everywhere on the screen, even where another component still shows it, and it is saved blank. A form inside a Flow section on a Form Template works the same way. Sections of one Form Template follow their own rule, below.

Learn more: [Conditional Logic](../form-configuration/conditional-logic.md).

### First Name and Last Name stay filled when a page that also asks them is hidden

On a Form Template where a later page asks a question again (First Name and Last Name, say) and a page rule shows that page only for some answers, the form could say "First Name: Is Required" and "Last Name: Is Required" at Continue or Submit while both names were filled in on screen. It happened when the person made the later page appear and then disappear again, for example by answering Yes and then No to the question that drives the rule. Deleting and retyping the names was the only way through.

Now, when a rule hides a page, the form keeps any answer that a page still on show asks. Only the questions the hidden page asks on its own are cleared, as before.

### Form Template: a field another section still shows keeps its answer

{% embed url="https://vimeo.com/1256318613" %}

On a Form Template where two sections ask the same question (First Name, say) and a rule in one of them hides it, the answer could be saved blank while the other section still showed it. It happened most when the other section was on another page: answer on page 1, look at page 2, go back and make the rule hide the question, then Save Progress. The saved submission had no First Name, and page 2 then came up empty.

Now, on one Form Template, a field keeps its answer while any section on a page that is showing still shows it: in its box, on the submission and in the save, and Continue or Submit does not say it is required. It clears only when no section shows it any more, whatever hid the last copy: a page rule, a page section rule, a section rule inside the form component, or a field rule. Every copy then goes blank, and it is saved blank. Shown again, it gets its answer back; a hidden field with a prefill value goes back to the prefill value, as before. A section on a page the person has not opened yet still counts as asking its questions, as page rules already did.

Forms on Flow screens work as before. A form inside a Flow section now follows that rule fully: a field its own rule hides clears in the template's other sections too and saves blank, where before the answer came back in the other section's box and was saved again once the person typed in that section.

Learn more: [Conditional Logic](../form-configuration/conditional-logic.md).

### Hiding a page with a Flow section keeps the answers from other pages

A Form Template page hidden by a page rule clears the answers to the questions on that page, so nothing a person can no longer see is saved. A page that held only a Flow section cleared answers it never asked: every new page section carries a Form Component name (Primary Contact Default unless you change it), and a section switched to Flow kept that name. Hiding the page then cleared First Name, Last Name and Email, even though the person had typed them on page 1. Next then reported First Name and Last Name as required, and the Email was lost with no message.

Now only a section that shows a Form Component (Field Set, Repeater or Table) puts its fields on the page. A Flow, Lightning Web Component or Display Text section adds no fields, so hiding its page clears nothing it does not show. Pages with Field Set, Repeater or Table sections clear exactly as before.

The same field list feeds the template's field inventory, which no longer lists the unused Form Component's fields under a Flow, Lightning Web Component or Display Text section.

### Submissions created by your own flow or Apex keep every value

A Form Submission that your own flow or Apex created, then handed to a Form Template, had no Unique Id. The form's sections match each other on it, so a record picked in a Lookup, a field shown in two sections and a recalculated formula could be lost on the way to the save.

Every new submission now gets a Unique Id when it has none, and a copy of a saved submission gets its own instead of failing on a duplicate value. Submissions saved earlier without one get it the next time they are updated. To fix them all at once, update them without changing anything.

A pre-fill template never gets a Unique Id, so a new submission copied from one never carries the template's.

### Pressing Enter no longer wipes a form

On a form section with a single text box, pressing Enter in that box reloaded the whole page as a blank form, and every answer typed so far was lost. It happened on any page, including a Flow Section whose screen uses the Flow Tool Kit form component; a section with two or more text boxes was never affected.

Now pressing Enter in a text box does nothing. Moving on is still Next, Continue or Submit. Nothing else about the keyboard changes: long text boxes still start a new line, and buttons still respond to Enter.

### Joined button bars keep every answer

{% embed url="https://vimeo.com/1255293036" %}

On a picklist question shown as Radio Buttons (a joined button bar), a click on an answer whose value has a space in it, such as Strongly Agree or Somewhat Better, was never saved. The button looked chosen, but going back to the page showed it blank, and a required question still said it needed an answer. It happened when the question was optional, or when it was required and its answers had descriptions in a hover bubble. Answers with one word, such as Yes or Agree, were saved.

Every click on a joined button bar is now saved, whatever the answer's value, and a second click on the chosen answer of an optional question clears it again as intended.

### A dollar sign in merged text shows exactly as stored

{% embed url="https://vimeo.com/1256315057" %}

A merge field now puts its value into the text exactly as it is stored. Before, a value holding a dollar sign could come out wrong: `US$$ 5` showed as `US$ 5`, and `5$'` lost characters.

- A value holding a dollar sign followed by an ampersand (`$&`) no longer stops the form with "Maximum call stack size exceeded".
- Every merge value format works as before: `$number` (with or without `toFixed`), `$currency`, `$date`, `$dateShort`, `$datetime`, `$time`, `$due` and `replaceAll`, and a plain merge field.

Labels, help text, display text, headers, footers and record cards merge answers and record fields into what people read. Prices, currency codes and notes often hold dollar signs, and they now read the same on the form as on the record.

### Form Template with several sections on one page loads again

Some Form Templates stopped loading in the Form Builder preview and on the form itself with "Form Load Error: Aggregate query has too many rows for direct assignment, use FOR loop". This happened in orgs with many long text fields on Form Submission, where a page with as few as 7 sections would not load. Now the number of sections on a page no longer matters. Nothing changes in how a template is built or shown.

### Record form messages now show on LWR sites

{% embed url="https://vimeo.com/1255295277" %}

On an LWR Experience Cloud site, the record form behind the Form (Dynamic Component) showed no pop-up messages when it sat on the page itself. After a save, people saw no "Saved Successfully!" message, and load and save errors did not pop up either. The same form on an Aura site showed them. A few other messages were missing on LWR sites too: the "Saved Successfully!" and error messages when someone edits a record's field in its edit window, the "Updated" message when someone picks a step on a Path picklist, and the reCAPTCHA messages on a form's buttons.

Now these messages show on LWR sites, as they do on Aura sites and Lightning pages. Nothing changes on Aura sites or in Lightning.

After a save, a record form on an LWR page shows its success message at the top of the page. To hide it, check **Hide Success Messages** in the Form (Dynamic Component) settings, under Confirmation Settings. Error and validation messages always show.

### A prefill flow's window no longer shows a close button that does nothing

{% embed url="https://vimeo.com/1255293538" %}

When a Form Template's prefill flow showed a screen, such as a Welcome back message or an "already started" notice, its window showed a close X. Only the flow can close that window, so clicking the X or pressing Escape did nothing, and the person could not tell why. This was most visible when a Design Block button opened the form in a window on an Experience Cloud site.

Now that window shows no close X while its flow runs, and Escape leaves it open, so nothing on screen offers a close that cannot happen. The person finishes the flow's screen, and the form window's own X closes the form as before.

### A File Upload's custom label keeps its links, sits right above its button, and is read on the button

{% embed url="https://vimeo.com/1255292556" %}

When a File Upload field had a rich text custom label, the label showed as plain text while the person could still upload a file. A link in the label, such as one to a blank form to download, could not be clicked; the label only showed as rich text once the field was read only or its file limit was reached. The label also sat noticeably higher above the Upload Files button than other fields' labels sit above their inputs, and a screen reader on the button heard only "Upload Files, Or drop files", not the question it answers and not that it is required.

Now:

- The custom label shows as rich text in every state, so links and formatting work while the Upload Files button shows. A required field shows its asterisk once, next to the label.
- The label sits right above the Upload Files button, the same as other fields.
- A screen reader on the Upload Files button hears the question first, then "Required" when the field is required, then "Upload Files".

This works in Lightning Experience, Aura sites and LWR sites.

Learn more: [File Uploads](../form-configuration/file-uploads.md).

### A Repeater or section that cannot read its Form Component says so

When a Repeater or a section uses a Form Component record that the person cannot read, it used to show Loading forever, with no error. On a site this happens when guests have no sharing rule on Form Component.

Now it shows a Form Load Error in its place:

"Form component Household_Member_Required_Row_v0 could not be read. Share the Form Component object with this user. For site guests, add a guest sharing rule on Form Component where Active equals True (Guest Forms Quickstart, step 5)."

The message names the component.

Learn more: [Guest Forms Quickstart: Share the records guests need](../how-to-guides/guest-forms-quickstart.md#5-share-the-records-guests-need).

### A Table that cannot read its Form Component says so

When a Table uses a Form Component record that the person cannot read, it used to leave an empty space where the Table should be, with the error only in a toast that disappears. On a site this happens when guests have no sharing rule on Form Component.

Now it shows the same Form Load Error that a Repeater or section shows, naming the component and saying to share the Form Component object with that user; for site guests, with a guest sharing rule on Form Component where Active equals True (Guest Forms Quickstart, step 5).

### A Repeater or section whose form cannot load says so

When a Repeater or a section could not load its form for any reason other than Form Component access, it showed the server error in a toast and the Repeater kept showing Loading forever. The person had nothing on the page telling them the form had failed.

Now it shows a Form Load Error in place of the form, with the same message the Form Template shows when it cannot load:

"Oops! Something went wrong."

The message on the page holds no technical text. The technical error still shows in a pop-up message, as on the Form Template. A Form Component the person cannot read keeps its own message, which says to share the Form Component object.

### A Dynamic Repeater whose form cannot load shows a plain message

When a Dynamic Repeater could not load its form component, it put the raw server error on the page, for example "Form Name is Not Valid (...)". Site visitors saw text meant for an admin.

Now it shows the same message the Form Template, Repeater and sections show when they cannot load a form:

"Oops! Something went wrong."

The page shows no server text, and the Try again button stays. A Form Component the person cannot read keeps its own message, which says to share the Form Component object. The Dynamic Repeater's own setup messages are unchanged.

### Form Banner Image URL works with a full https link

When Form Banner Image held a full https link to an image hosted outside Salesforce, the Form Banner Image URL field put the org's address in front of it, so a report, email or page that used Form Banner Image URL showed no banner. The form's own Banner section was not affected.

Now a full http or https link in Form Banner Image comes through Form Banner Image URL as it is. A Salesforce image picked with the image selector works as before. The fix is the same on Form Template, Form Template Page, Form Template Page Section and Campaign.

The field help also changed: Form Banner Image URL is read only, so to change the banner, edit Form Banner Image, where you can paste a full https link or pick a Salesforce image.

### Flow Tool Kit NPC extension: form conversions use the Nonprofit Cloud flows

When the Flow Tool Kit NPC Form Template Extension is installed from the public Flow Tool Kit repository, its **Apply Conversion Mapping Defaults** step now does its work, so form conversions use the Nonprofit Cloud flows. Before, the step finished as a success but changed nothing, and conversions kept using the base flows.

## Documentation updates

### Merge value formats: a new video and fuller documentation

{% embed url="https://vimeo.com/1256069957" %}

A new walkthrough shows every merge value format, typed into a field label in the Form Builder with the result live in the preview: `$currency`, `$number`, `$number` with `toFixed`, `$date`, `$dateShort`, `$datetime`, `$time`, `$due` and `replaceAll`.

The Formatting Merge Values documentation now lists every format with an example and the field types it reads, the steps to add one (Copy merge field copies the plain `{{Field__c}}`; type the format in front by hand), every place merge values work, and what an empty value shows.

A raw `1250.5` or `2026-07-26` in a label reads like a database. One word in front of the field name shows `$1,250.50` or `July 26, 2026` in the viewer's own language and locale.

`$time` and `$datetime` read Date/Time fields; a Time field's value is shown as stored. An empty value shows nothing, except `$number`, which shows `0`.

Learn more: [Field Labels Help Text: Formatting Merge Values](../form-configuration/field-labels-help-text.md#formatting-merge-values).

### Form Flow User can save the same submission again

The Permission Sets, Troubleshooting and Known Limitations pages used to say that a portal user who holds only the **Form (Flow User)** permission set cannot finish Save Progress or Submit, because the set grants no Edit on Form Submission. That has not been true since 5.3: Save Progress, a page change that saves, and Submit all run the save flow, **(Form) Upsert | Overridable**, which does the update for them, so the user can save a draft again and again. The pages now say so.

They also list the few cases that still need Edit from a permission set of your own: autosave of a saved submission, **Email me a resume link** for a signed-in user, and an override of the save flow set to User Context, Enforces User Permissions.

Learn more: [Permission Sets: Form Flow User](../getting-started/permission-sets.md#form-flow-user).

### Site guests and record Form Components: what to share

A record Form Component (a name ending in `_v0`, `_v1` and so on) is a record, so a site guest can read it only through a guest sharing rule. That applies wherever the component appears: in a section, a Repeater or Table, and as a Form Template's Header or Footer. Metadata components built in the Form Builder need nothing.

The guest documentation now says so wherever an admin sets up a site:

- **Guest Forms Quickstart, step 5** names the Header and Footer along with sections, Repeaters and Tables, and says to keep each component your forms use Active, since the rule shares only active ones. Its troubleshooting table has a row for "Form component ... could not be read" and a missing header or footer.
- **Form Components System** has a new section, "Site guests and record components", with the rule step by step and what it exposes: the form's design, never anyone's answers.
- **Deploy to Experience Cloud**, step 3, lists the Form Component rule.

Without the rule, the part of the form that uses the component shows a Form Load Error naming it, and the rest of the form still loads.

Learn more: [Guest Forms Quickstart: Share the records guests need](../how-to-guides/guest-forms-quickstart.md#5-share-the-records-guests-need) and [Form Components System: Site guests and record components](../form-configuration/form-components-system.md#site-guests-and-record-components).

---

Using LWR sites? [Publish your site after upgrading](https://common-unite.gitbook.io/flow-tool-kit-or-form-and-table-builder/experience-cloud/lwr-site-component-support) so it picks up the latest package code from the LWR cache.
