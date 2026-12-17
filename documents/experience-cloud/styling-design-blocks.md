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
5. Set the background colour, width and padding under **Background** and **Spacing**, as on any block. A Heading takes a colour behind it, not a photo, gradient or texture.

**Next Design** cycles three starting points: the plain title, a numbered title and a title with the Side Rule and pills.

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
* Owner, and other lookups that can point at more than one object, cannot be opened. Lookups you cannot read are not offered.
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

Switching **Display** keeps every item and its Open on Load tick.

A Text block has no **Hover** in its **Motion** pane: it is reading copy, and moving paragraphs under the pointer looks broken. **Entrance** still works. A Text block saved with a hover earlier no longer moves on the page.

**An empty item is left off.** On the live page, an item whose body comes out empty for this record, because its field is blank or the visitor cannot read it, is not shown: no empty tab, no empty accordion row, no gap. A body with typed text and one blank field still shows; only a body with no text at all is left off. When every item is empty, the whole block is left off, heading included, and it takes no space on the page, the same as a block its visibility rule hides. In Experience Builder every item always shows, an empty one dimmed and tagged, so you can still find and edit it.

**Guests.** A guest sees only the fields the site's guest access lets them read. An item whose field a guest cannot read is simply left off for that guest; nothing says why. Grant read on the object and the fields, and share the records with the guest user, as for forms (see Guest User Considerations).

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
