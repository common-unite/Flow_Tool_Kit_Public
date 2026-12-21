# Styling Design Blocks

The Form (Design Block) component takes its look from three places, strongest first:

1. **The block's own settings in Experience Builder.** A Brand Color, Card Background or padding an editor picked on a block always wins for that block.
2. **Your site's Theme panel.** The brand color and fonts you set for the site flow into every block, with no CSS.
3. **Site CSS.** For anything the Theme panel does not cover, a short list of `-override` tokens restyles every block at once.

## Add a design block to a page

1. Open the site in Experience Builder and go to the page.
2. In the **Components** panel, search for **Design Block** and drag **Form (Design Block)** onto the page.
3. In the block's properties, under **Choose a Section Type**, pick a type such as **Heading**, **Text**, **Hero**, **Stats**, **Timeline**, **Cards**, **Steps** or **Pricing**. The block arrives filled with sample content.
4. Click **Next Design** to cycle through other looks for the same type.
5. Open each row under **Content** (Heading, Body, Badges, Buttons, Media, Footnote) and replace the sample content with yours. **Layout** and **Style** hold the arrangement, spacing and background.
6. **Publish** the site.

This video adds a Hero section above a form on an LWR site, tries another design and replaces the sample heading:

{% embed url="https://vimeo.com/1242892294" %}

## Give a section a simple title

Use the **Heading** type when a section needs a title and nothing else. Don't borrow a Callout, a Hero or Experience Builder's divider for it.

1. Add a Form (Design Block) above the section and pick **Heading**. It opens on a left-aligned title with sample text.
2. Under **Heading**, type the **Eyebrow**, **Title** and **Subtitle**. Leave any of them empty and it is left out, with no gap. A Heading has no body text: put paragraphs in a Text block under it.
3. Still under **Heading**:
   * **Heading Level** sets the title's tag and size: **H2** for a section title (the default), **H1** only for the page's own title, **H3** for a smaller title inside a section.
   * **Number** puts a number in front of the title, as tall as the title at every Heading Level, such as 01 for the first step. Type it; leave it empty for none. **Number Color** sets its colour; empty follows the block's Accent Color.
   * **Space Below Heading** is the only space under the heading's last line. At **None** the line sits on the block's bottom padding; lower **Padding Bottom** under **Spacing** to bring it closer to the edge.
   * **Side Rule** draws a coloured line down the left of the block, with its own **Side Rule Color**. It is the Border pane's left side, so turning it on in either place shows in both.
4. Under **Badges**, add pills such as "Open now" if you want them. Badge Position places them above the title or below the heading, and Badge Alignment sets their alignment.
5. Set the background colour, width and padding under **Styles and palettes** and **Spacing**, as on any block. A Heading takes a colour behind it, not a photo, gradient or texture.

**Next Design** cycles three starting points: the plain title, a numbered title and a title with the Side Rule and pills.

## Join a block to the one above it

To make two blocks read as one, select the lower block, open **Spacing** and turn on **Attach to Previous**. The block moves up against the block above it.

The gap closes completely, on desktop and on a phone, whether the two blocks share a page section or each has its own. A Margin or an Overlap you set on either block still applies.

**If a gap stays,** there is more than 64px between the two blocks, such as a section with large padding or another component in between. Attach to Previous then moves the block up by 24px only, so it never covers something else on the page. Lower the section's padding, or drag the lower block into the section that holds the block above it.

On an LWR site, **Publish** the site to see the change on the live page.

## Show the page's record in a block

A block on a record page, or on a page opened with `?recordId=` in its address, can show that record's fields. Pick the object once and every rich text box offers **Insert Field**, so you pick fields from a list instead of typing them.

1. Select the block. Under **Object**, just below **Next Design**, pick the object the page shows, such as **Contact**. It is optional. The list holds every object you can read, each with its API name under its label, the same list as the Object in **Visibility**. Click into the box for a short reminder of what it does.

   ![The Object list open in a Design Block's properties: every object you can read, its API name under its label, with the reminder shown while the box has focus](../.gitbook/assets/1645-design-block-object-setting.png)

2. Open any pane with text, such as **Heading** or **Items**. In a rich text box, place the cursor and click **Insert Field** (the merge field button in the toolbar).
3. Pick a field. Search by its label or API name. It goes in at the cursor as a merge field, such as `{{Name}}`, with the format it needs: a currency field arrives as `{{$currency.AnnualRevenue}}`, a date as `{{$date.CloseDate}}`.
Each field shows its label, and under it the field's API name and type, such as **Annual Revenue** over `AnnualRevenue (currency)`.
4. To use a related record's field, click a lookup, such as **Account** (a lookup shows an arrow at its right). Its fields open, with the path shown above them (Contact > Account). Pick **Account Name** and `{{Account.Name}}` goes in. Lookups open four deep, so from a Contact you can reach the account's parent's parent's parent: `{{Account.Parent.Parent.Parent.Name}}`. A crumb in the path takes you back. A search finds a field in any lookup you have opened, such as "Account > Annual".
5. **Publish** the site.

* The record still comes from the page: the block's **Record Id** (`{!recordId}`) or the `?recordId=` in the address. The object only decides which fields Insert Field lists.
* The object is the same one the **Visibility** rule uses. Set it in either place and it shows in both. Changing it starts the Visibility rule's conditions over, because conditions belong to their object. When the block has conditions, a warning under the Object box says how many will be cleared: choose **Change Object** to go ahead, or **Cancel** to keep the old object and its conditions. A block with no conditions changes object with no warning. Removing the Visibility rule keeps the object. To take the object off, choose **None** in the list; it is offered while the Visibility rule has no conditions.
* A lookup that can point at more than one object, such as the Owner of a Case (a user or a queue), opens to **Name** only, since that is the field they share. An Owner that is always a user, as on Contact, lists all the user's fields. A lookup that can point at about a hundred objects, such as What on a Task, cannot be opened. Lookups you cannot read are not offered.
* Names follow Salesforce's own rules. A signed-in visitor who can see the record gets the name of the person its lookup points at, even with no access to that person's user record. Their other fields, such as Email, stay empty. Leave the name out when visitors should not learn it. On a site that shows nicknames, a visitor who has access to the person gets the nickname, and one who has no access gets the real name.
* **Guests and a live Repeater.** A **Form (Dynamic Repeater)** on an Experience Cloud site loads its records through Salesforce's GraphQL API, which new orgs block for guests. To show the list to visitors who are not signed in, go to **Setup > UI API Access Controls** and turn off **Block GraphQL API for Guest Users** (it then reads **Allowed**). While it is blocked, guests see "Records could not be loaded. Check object and field access, filters, and the form configuration." Signed-in visitors are not affected. Guests still need the records shared with them. A card with `{{Owner.Name}}` shows guests the real name of the person who owns the record, even on a site that shows nicknames, so leave it off a public list unless you mean to publish it. A queue's name stays empty for guests.
* If the page's record is another object than the one you picked, Experience Builder shows a grey line at the top of the block, such as "This page's record is an Account; the field list is for Contact." Visitors never see it. On the live site the fields that object lacks come up empty, and the block writes one line in the browser console starting `siteDesignBlock:`.
* A visitor sees only the fields their profile can read; others come up empty. For a site guest, share the record and its parents with the guest user and grant read on the fields.
* A block saved before the Object setting existed opens with no object and works as before. You can still type merge fields by hand.

## Show long text from the record: paragraphs, an accordion or tabs

Use the **Text** type for long, formatted text such as a program description, eligibility, what a fund pays for and how to apply. Each part is an item with a **Title** and a **Body**, and the same items can be shown three ways.

1. Add a Form (Design Block) and pick **Text**. Set its object first (see "Show the page's record in a block" above) so each Body offers **Insert Field**.
2. Open **Items**. Choose a **Display**:
   * **Text**: each item's body as paragraphs, under its title if it has one. **Columns** (1 to 4) puts the items side by side.
   * **Accordion**: each item is a row a visitor opens. **Behaviour** is **Single** (opening one row closes the one that was open) or **Multiple** (rows open and close on their own). Tick **Open on Load** on an item to have it start open. **Borders** sets the lines: **All** (above, between and below the rows), **Dividers** (between the rows only) or **None**.
   * **Tabs**: each item is a tab. Tabs that do not fit, on a phone for example, go into a **More** menu.
   **Columns** shows only for the Text display. Accordion and Tabs run their text full width, and a Columns value set before you switched Display is ignored. Columns step down on narrow blocks: 4 to 2 at tablet width, and every count to 1 on a phone.
3. Add an item for each part. In its **Body**, type text, use the toolbar for lists, headings, alignment and indents, and click **Insert Field** to pull in a field, such as a Rich Text Area field, which keeps its own formatting. A plain Long Text Area or Text Area field keeps the lines it was typed on. A body can mix typed text and fields.
4. On Accordion and Tabs, give every item a **Title**. A title is plain text there, and an item with no title is left off (its row in the list says so).

Switching **Display** keeps every item, its Open on Load tick and its eyebrow and card settings.

### Highlight one item

On the **Text** display, an item can stand out from the text around it, such as "This year's priority" beside the eligibility rules.

1. Edit the item. Type a small label in **Eyebrow**; it shows above the title. Leave it empty for none.
2. Tick **Display as Card**. The item goes in a padded box, and two settings appear: **Card Style** (Flat Fill to start with) and **Background Color**.
3. To color the words, open **Overrides for this one** and set **Eyebrow Color** or **Title Color**. For every item at once, use the **Eyebrow Color** and **Title Color** under the item list.

Text with no color of its own turns light or dark to read on the box. Leave **Background Color** empty to keep the Card Style's fill; **Brand Gradient** always paints its own. The edges of the box line up with the paragraphs above and below, and its words sit a little way inside.

The eyebrow and the card show on the Text display only. Accordion and Tabs show the item without them, and bring them back when you switch to Text again. An item with an eyebrow but no body still counts as empty.

A Text block has no **Hover** in its **Motion** pane: it is reading copy, and moving paragraphs under the pointer looks broken. **Entrance** still works. A Text block saved with a hover earlier no longer moves on the page.

**An empty item is left off.** On the live page, an item whose body comes out empty for this record, because its field is blank or the visitor cannot read it, is not shown: no empty tab, no empty accordion row, no gap. A body with typed text and one blank field still shows; only a body with no text at all is left off. When every item is empty, the whole block is left off, heading included, and it takes no space on the page, the same as a block its visibility rule hides. In Experience Builder every item always shows, an empty one dimmed and tagged, so you can still find and edit it.

**Guests.** A guest sees only the fields the site's guest access lets them read. An item whose field a guest cannot read is simply left off for that guest; nothing says why. Grant read on the object and the fields, and share the records with the guest user, as for forms (see Guest User Considerations).

## Let a timeline follow the record's dates

A milestone in a **Timeline** block, or in a Hero whose **Media** is Timeline, has a **State**. **Dynamic** works the state out from the milestone's date each time the page loads, so nobody has to come back and change it. A new milestone starts on Dynamic.

| The date in Detail | Dynamic shows |
| --- | --- |
| After today | **Upcoming** |
| Today | **Current** |
| Before today | **Done** |

1. Set the block's object first (see "Show the page's record in a block" above).
2. Open the milestone. In **Detail**, click **Insert Field** and pick a **Date** or **Date/Time** field, such as `{{$date.CloseDate}}`. A date on a related record works too.
3. Leave **State** on **Dynamic**, save the milestone and **Publish** the site.

* **Detail must hold the date field and nothing else.** With anything else, Dynamic shows **Upcoming**: a date you typed, "January 2028", a range, a field with words beside it ("Closes" and the date), a text or formula field that is not a date, or a blank date. Put the words in **Title** instead.
* **Dynamic never shows Warning.** Choose Warning yourself.
* **A state you choose always wins.** Upcoming, Current, Done and Warning stay as you set them, whatever the date.
* **Today** is the day in the Salesforce time zone of the person viewing the page. For a visitor who is not signed in, it is the time zone of the site's guest user. A Date/Time field counts as its day, so it is Current for that whole day.
* A visitor who cannot read the date field sees the milestone as Upcoming. For a site guest, share the record and grant read on the field.
* Experience Builder has no record on most pages, so a Dynamic milestone shows as Upcoming there. Check it on the live page.
* A milestone saved before Dynamic existed keeps the state it had. To make it follow its date, open it and choose Dynamic.

## Set a title's heading level

Every block that has a title offers **Heading Level** in its **Heading** pane: Hero, Heading, Text, Cards, Steps, Callout, Facts, Timeline, Pricing, Table, Pills, Image, Gallery and Carousel, and a Call to Action block placed before that type was retired. It sets the title's tag, which screen readers and search engines read, and its size.

* **H1** is the page's own title. Use one per page.
* **H2** is a section title. It is the default for every block except the Hero.
* **H3** is a smaller title inside a section.

A Hero starts on **H1**, since its title is usually the page title. A Hero whose header sits **above** its two columns starts on **H2**, as it always drew. A block placed before Heading Level existed keeps the tag it had until you choose another.

Each level steps by the same amount: an H1 is about a third larger than an H2, as an H2 is about a third larger than an H3. On a wide screen that is 53px, 40px and 30px; in a narrow column, 36px, 28px and 22px.

An **Image** block takes the level at every **Caption Style**. With a caption under or over the photo, the caption's title is the block's heading and stays caption-sized: 21px at H1, 16px at H2 and 14px at H3. With **No caption**, the title sits above the photo at the full title size. A **Quote** has no title, so it has no Heading Level.

## Show a block to some people only

A block's **Visibility** pane shows or hides it with a rule on the page's record, the device or the person viewing. Its Object is the block's object, the one under **Object** below **Next Design**.

* For site visitors who are not signed in, use **User.IsGuest**, or **User.Profile** or **User.Role** equals **Guest**: a site visitor's Profile and Role both read as Guest. Use the word Guest, not the site's guest user profile name.
* For signed-in users, use **User.Profile** or **User.Role** with the real profile or role name.
* To show a block only before or after a day, compare a date field with **Today**, **Now** or **A specific date**. See [Dates, Today and Now](../form-configuration/conditional-logic.md#dates-today-and-now).
* To target people by profile, permission or user field across a whole site, Experience Cloud's own audiences and component visibility rules may suit better. Experience Builder sets them per component, and they are kept in the site rather than in the block.
* Experience Builder's canvas and Preview show every block, hidden or empty, so you can edit it. A site page shown inside a frame on another website is not Builder: it follows its rules and leaves empty blocks off, exactly like the live page.

## Brand every block from the Theme panel

Set your site's colors and fonts in Experience Builder's **Theme** panel and every design block follows. The blocks read the values the site publishes as styling hooks, on Aura and LWR sites alike:

| Theme panel value | Site hook | What follows it in the blocks |
|---|---|---|
| Brand color | `--dxp-g-brand` | Buttons, icon tiles, gradients and hover chrome |
| Brand color, first shade | `--dxp-g-brand-1` | The accent: gradient stops, checklist ticks, highlights |
| Body font | `--dxp-s-body-font-family` | All block text |
| Heading font | `--dxp-g-heading-font-family` | Block headings |

This is the recommended way to brand blocks. Nothing else is needed for most sites.

## Palettes: one look for every block

A design block wears a palette: a named set of colours, heading sizes, corners, line heights and shadow. Pick it on the block under **Styles and palettes**, on the **Styles** tab, in **Palette**, where each palette shows its description. Change a palette once and every block that wears it follows, on every site in the org.

Every org starts with three palettes, installed with the package: **Primary**, the main look; **Secondary**, a soft tint; and **Contrast**, dark with light text. Add as many more as you like, for example Grantmaking Primary or Events.

**Next Design** saves a palette on the block and never a color, so every sample design arrives in your palettes' colors.

### Create and edit palettes in the block

Editing palettes needs the **Customize Application** permission. Without it you can still pick a palette for a block, but you do not see the editing tools.

1. In Experience Builder, select any design block, open **Styles and palettes** and choose the **Palettes** tab.
2. In **Palette to edit**, choose a palette, or choose **New** beside it to start a new one with empty fields.
3. Give it a **Label** and, if you like, a **Description**, a short line shown under the label in the Palette list. A new palette shows the **API name** it will get, made once from the label (Grantmaking Primary becomes `Grantmaking_Primary`). A new palette is saved when you leave the Label, so type the whole label first. The API name never changes, so you can rename the label later and every block keeps its palette.
4. Fill in what you want under **Colours**, **Headings**, **Shape**, **Text rhythm** and **Shadows**. Each color has the same color picker and **Opacity %** as the block's own colors. Each number is a slider between its limits that shows its value. **Reset** beside a color or a slider puts it back to blank. Leave a field blank to keep the blocks' built-in look. A dark **Background** makes the palette dark, so its blocks use light text; a blank or light one keeps dark text.
5. There is no Save button: each change saves itself a moment after you make it, like every other setting in the panel. A new palette joins the **Palette** list; to put it on the block, go back to the **Styles** tab and choose it there. Every block on the page that wears the palette changes at once, and every other page shows it the next time it opens.

| Field | What it does | Blank means |
|---|---|---|
| Description | A short line on when to use the palette, shown in the Palette list | No line |
| Background, Heading, Body text, Brand, Accent, Card | The palette's colors, picked with the color picker and an Opacity % (saved as `#032D60`, or `rgba(255, 255, 255, 0.8)` below 100 %). Captions are worked out from Body text, one step lighter. A dark Background also makes the palette dark: its blocks use light text and dark-background button colors | The built-in color |
| Lines | One color for every border, divider and table rule | Each block's own tuned lines |
| H1, H2, H3 size | The desktop size in px (20 to 80, in 1 px steps). The phone size follows at the built-in ratio, so titles stay responsive | 53, 40 and 30 |
| Corners | A percentage of the built-in corners (0 to 200, in 10 % steps). Every corner scales by it, so smaller corners still sit inside bigger ones. 0 is square; pills stay pills | 100 |
| Body and Heading line height | A percentage of the built-in line height (80 to 140, in 5 % steps) | 100 |
| Shadow strength and tint | How strong card and button shadows are (0 to 200 %, in 10 % steps; 0 removes them) and their color. A card's **Card Style** still picks which shadow it wears | 100, and each shadow's own tint |

A block whose palette has been deleted goes back to Site default, the site's Theme panel look; in Experience Builder it says **Palette X not found**.

### Where palettes live, and moving them between orgs

Palettes are rows of the **Site Design Palette** custom setting (`FlowToolKit__Site_Design_Palette__c`), one row per palette. The row **Name** is the API name; the fields are the ones in the table above.

- **Export** and **Import**, two buttons at the foot of the Palettes tab: **Export** copies the org's palettes to the clipboard. In the other org, **Import** opens a window; paste them in and choose **Import** there to save them. Palettes are matched on API name, so importing twice updates them instead of making copies.
- **Data tools**: export and import the custom setting's rows with Data Loader, or `sf data export tree` and `sf data import tree`, matching on Name. This also needs Customize Application.
- **Delete** a palette in Setup: **Custom Settings**, **Site Design Palette**, **Manage**. The editor has no Delete.
- **Upgrades** never change your palettes. Each upgrade adds Primary, Secondary or Contrast back only if that row is missing.

### Set palettes in CSS instead

You can also set a palette's colors with a stylesheet. A palette saved in the editor writes its values on the page, and those beat a stylesheet. So for a palette you set in CSS, either clear its fields on the **Palettes** tab (a blank field writes nothing, so your stylesheet shows), or add `!important` to your variables, or simply edit the palette in the editor instead.

Set the palettes in the site's head markup, the same way on Aura and LWR sites and whatever theme the site uses. In Experience Builder open **Settings**, **Advanced**, **Edit Head Markup**, paste the example inside a `<style>` tag, save, then **Publish** the site: the blocks show a head markup change only after a publish. Copy this and change the values:

```css
:root {
    /* Palette 1: Primary */
    --ftk-pal-primary-bg: #FFFFFF;
    --ftk-pal-primary-heading: #2B1B3D;
    --ftk-pal-primary-text: #4A3F57;
    --ftk-pal-primary-brand: #7A2E8E;
    --ftk-pal-primary-accent: #E0A526;
    --ftk-pal-primary-card: #FFFFFF;
    --ftk-pal-primary-mode: light;

    /* Palette 2: Secondary */
    --ftk-pal-secondary-bg: #F6F0F9;
    --ftk-pal-secondary-heading: #2B1B3D;
    --ftk-pal-secondary-text: #4A3F57;
    --ftk-pal-secondary-brand: #7A2E8E;
    --ftk-pal-secondary-accent: #E0A526;
    --ftk-pal-secondary-card: #FFFFFF;
    --ftk-pal-secondary-mode: light;

    /* Palette 3: Contrast */
    --ftk-pal-contrast-bg: #2B1B3D;
    --ftk-pal-contrast-heading: #FFFFFF;
    --ftk-pal-contrast-text: #E4DCF2;
    --ftk-pal-contrast-brand: #F4BE45;
    --ftk-pal-contrast-accent: #FFB199;
    --ftk-pal-contrast-card: #3A2850;
    --ftk-pal-contrast-mode: dark;
}
```

Every variable, and the sample a block shows when the site does not set it:

| What it controls | Primary | Secondary | Contrast |
|---|---|---|---|
| The block's background, and both ends of its gradient | `--ftk-pal-primary-bg`<br>none: the page shows through | `--ftk-pal-secondary-bg`<br>`#EEF1F4` | `--ftk-pal-contrast-bg`<br>`#032D60` |
| Headings, card titles and strong text | `--ftk-pal-primary-heading`<br>`#032D60` | `--ftk-pal-secondary-heading`<br>`#032D60` | `--ftk-pal-contrast-heading`<br>`#FFFFFF` |
| Body text | `--ftk-pal-primary-text`<br>`#425466` | `--ftk-pal-secondary-text`<br>`#425466` | `--ftk-pal-contrast-text`<br>white at 78% |
| Brand: buttons, links, small labels, icons, numbers and, on a light palette, the tint over a photo | `--ftk-pal-primary-brand`<br>`#2E844A` | `--ftk-pal-secondary-brand`<br>`#2A7C44` | `--ftk-pal-contrast-brand`<br>`#53B95B` |
| Accent: the second brand color, for fills, pills and highlights. Words on an accent fill take the palette's heading color, or its background on Contrast, so pick an accent those read on | `--ftk-pal-primary-accent`<br>`#F4BE45` | `--ftk-pal-secondary-accent`<br>`#F4BE45` | `--ftk-pal-contrast-accent`<br>`#8EE39A` |
| Cards, tables and panels inside the block | `--ftk-pal-primary-card`<br>`#FFFFFF` | `--ftk-pal-secondary-card`<br>`#FFFFFF` | `--ftk-pal-contrast-card`<br>white at 8% |
| Whether the palette is light or dark: the word `light` or `dark` | `--ftk-pal-primary-mode`<br>`light` | `--ftk-pal-secondary-mode`<br>`light` | `--ftk-pal-contrast-mode`<br>`dark` |

**Pick colors that read.** In each palette, the heading and text colors must read on both the background and the card color, and the brand must read on the background. Set the mode to `dark` whenever the background is dark: it is how a block knows to use light text. (A palette saved in the editor works its mode out from its Background, so you only set the mode word in CSS.)

**What wins.** A color set on the block, then its palette, then the site's own colors.

**Blocks that name no palette.** A palette applies only when a block picks one. A block left on **Site default** keeps following the site's Theme panel brand, even though Primary is installed, so an upgrade changes nothing on your pages. A color saved on the block stays.

Any palette's variables follow the same pattern, `--ftk-pal-<API name>-<slot>`, for example `--ftk-pal-Grantmaking_Primary-brand`. The non-color slots are `-h1-size`, `-h2-size`, `-h3-size` (a size, such as a `clamp()`), `-radius-scale`, `-body-leading-scale`, `-heading-leading-scale` and `-shadow-strength` (each a factor, `1` for the built-in look) and `-shadow-tint` and `-lines` (colors).

### One background for every block

`--ftk-site-block-bg` colors the background of every block that has none of its own and wears no palette with one. Primary uses it too until `--ftk-pal-primary-bg` is set. Keep it light; for a dark look, set the Primary palette with the mode `dark`.

```css
:root {
    --ftk-site-block-bg: #FAF7F2;
}
```

### Clear the colors saved on an older block

A block that keeps its old colors has them saved on it. Open it, go to **Styles and palettes** and choose **Clear Colors** on the **Styles** tab. It says how many colors it removes and which palette the block takes, and changes nothing until you confirm. The block gets the palette that matches how it looked, so a navy block becomes Contrast and stays dark. Colors set on its items and buttons stay.

## Site CSS: the override tokens

When the Theme panel does not cover something, set these tokens in the site's CSS. In Experience Builder open **Theme**, then **Edit CSS**, and define them on `:root`:

```css
:root {
    --ftk-site-brand-override: #7526e3;
    --ftk-site-part-gap-override: 24px;
}
```

Use the exact `-override` name. Each base token reads its override first, then the Theme panel hook, then the built-in default.

| Token | Controls | Default |
|---|---|---|
| `--ftk-site-brand-override` | The brand color, replacing the Theme panel's | Theme brand color, else `#0176d3` |
| `--ftk-site-accent-override` | The accent color | Theme brand color's first shade, else the brand |
| `--ftk-site-font-override` | The font for all block text | Theme body font, else the SLDS font |
| `--ftk-site-heading-font-override` | The font for block headings | Theme heading font, else the body font |
| `--ftk-site-white-override` | The "paper" white used on dark surfaces | `#ffffff` |
| `--ftk-site-part-gap-override` | The one gap between a block's parts: header, stats, buttons, footnote | `28px` |
| `--ftk-site-ease-override` | Hover and motion easing | `200ms cubic-bezier(0.22, 0.61, 0.36, 1)` |
| `--ftk-site-shadow-sm-override`, `-md-`, `-lg-`, `-xl-override` | The four elevation tiers | SLDS global shadows |
| `--ftk-site-texture-color-override` | Background texture line color | `rgba(5, 7, 15, 0.06)` |
| `--ftk-site-scrim-override` | The tint laid over a photo behind white copy | The brand, darkened |

Dark sections re-tune some ink and line colors so text stays readable on dark backgrounds; that is part of the block's design, not something site CSS changes. A card with a **Card Background** reads on its own fill instead: text with no color set is dark on a light card and white on a dark one, whatever the section, while a color the editor set always wins.

## Older tokens (deprecated)

Before the Theme panel wiring, the blocks documented a longer list of `--ftk-site-*` tokens. **They still work**: a site that sets one keeps its value. They are deprecated: no new tokens join this list. For new styling, use the Theme panel, a block's own settings, or the override tokens above.

These are set by their own name on `:root`. Where a block's own setting covers the same thing, the block's setting wins for that block.

### Palette and inks

| Token | Controls |
|---|---|
| `--ftk-site-accent` | Accent color; prefer `--ftk-site-accent-override` |
| `--ftk-site-card-bg` | Card fill for every card surface style |
| `--ftk-site-gold` | Warning and highlight accents (timeline warning ring) |
| `--ftk-site-heading-ink` | Heading text color |
| `--ftk-site-ink`, `--ftk-site-ink-soft`, `--ftk-site-ink-muted` | Body text inks, strongest to lightest |
| `--ftk-site-ink-accent` | Accented inline text (links, emphasis) |
| `--ftk-site-ink-inverse`, `--ftk-site-ink-inverse-soft`, `--ftk-site-ink-inverse-muted` | Text on dark surfaces, strongest to lightest |
| `--ftk-site-warning-ink` | Warning text (timeline states) |
| `--ftk-site-facts-label-ink`, `--ftk-site-facts-value-ink` | Facts rows label and value inks |
| `--ftk-site-check-fill` | Fill behind a checklist bullet's tick |

### Lines, chrome, shadows

| Token | Controls |
|---|---|
| `--ftk-site-hairline-border` | Card outlines (full border shorthand, for example `1px solid #ddd`) |
| `--ftk-site-line`, `--ftk-site-line-border`, `--ftk-site-line-ring` | Dividers, tracks and rings on light sections |
| `--ftk-site-line-inverse` | The same structures on dark sections |
| `--ftk-site-veil`, `--ftk-site-veil-line` | Translucent panel fills and their edges |
| `--ftk-site-shine` | The shine-sweep highlight gradient |
| `--ftk-site-shadow-raised`, `--ftk-site-shadow-raised-hover` | Elevated card shadow and its hover state |
| `--ftk-site-shadow-deep`, `--ftk-site-shadow-deep-hover` | Deep drop shadow and its hover state |
| `--ftk-site-shadow-soft`, `--ftk-site-shadow-gradient`, `--ftk-site-shadow-inset`, `--ftk-site-shadow-inset-hover` | Top bar, gradient card, and inset surface shadows |

### Typography

| Token | Controls |
|---|---|
| `--ftk-site-h1-size` | A block title at Heading Level H1 (a Hero's by default) |
| `--ftk-site-h2-size` | A block title at Heading Level H2, the default for most blocks |
| `--ftk-site-h3-size` | A block title at Heading Level H3, and the H2 of the compact Facts, Gallery and Timeline headers |
| `--ftk-site-title-size` | A hero's Body Title |
| `--ftk-site-card-title-size` | Card titles |
| `--ftk-site-subheading-size` | Subheadings and lead paragraphs |
| `--ftk-site-quote-size`, `--ftk-site-price-size` | Quote text, pricing figure |
| `--ftk-site-stat-size`, `--ftk-site-stat-inline-size` | Stat numbers, large and inline |
| `--ftk-site-button-size` | Button labels |
| `--ftk-site-text-xs`, `-sm`, `-md`, `-lg` | The four supporting text tiers |
| `--ftk-site-weight-regular`, `-medium`, `-semibold`, `-bold`, `-heavy` | The five weight roles (400 to 800) |
| `--ftk-site-heading-leading`, `--ftk-site-body-leading` | Heading and body line height |
| `--ftk-site-caps-tracking`, `--ftk-site-display-tracking` | Caps-label and display-heading letter spacing |

### Radii and spacing

| Token | Controls |
|---|---|
| `--ftk-site-radius` | The main card and image radius |
| `--ftk-site-radius-sm`, `-md`, `-lg` | Buttons, tiles and large panels |
| `--ftk-site-radius-pill`, `--ftk-site-radius-round`, `--ftk-site-radius-shell` | Pills, circles, and the inset page shell |
| `--ftk-site-card-pad` | Interior padding of every card family |
| `--ftk-site-grid-gap` | Gap between cards in a grid |
| `--ftk-site-button-gap`, `--ftk-site-buttons-gap` | Gap between buttons; space above the button row |
| `--ftk-site-header-gap` | Space between a section header and its content |
| `--ftk-site-body-gap`, `--ftk-site-stats-gap`, `--ftk-site-bullets-gap` | Space under a hero's body copy, inline stats and bullets |
| `--ftk-site-buttons-below`, `--ftk-site-badges-gap` | Space under the button row; space under the badges |
| `--ftk-site-footnote-gap` | Space above the footnote |
| `--ftk-site-pad-top`, `-right`, `-bottom`, `-left` | Section padding (also set per block in the Builder) |
| `--ftk-site-pad-mobile`, `--ftk-site-inset-gutter` | Mobile edge padding; inset-shell gutter |

`--ftk-site-split-gap`, listed here before, was never read by any block and is gone from this page.
