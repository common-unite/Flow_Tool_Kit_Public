# brand-kit

Optional: pulls an organization's colors, fonts, images and voice from its website and keeps them as a brand kit in your Claude account, for reuse.

Run it as `/flow-tool-kit:brand-kit`, or just describe what you want and Claude picks it.

## What it's for

Gathers an organization's look and voice from its website (logos, colors, fonts, button and border styles, photos, and the program page's own words) so forms and site pages look and read like the organization made them. Colors and fonts are read from the site's own stylesheets by default. It then asks: 'Do you want exact colors and fonts from the rendered page? That needs Chrome access.'

It also writes a program voice for each form. When the source, the brief or you name the program a form serves, it reads that program's page and writes its own names, phrasing and sample copy, so intro descriptions, blurbs, site and form blocks, question labels, help text and the confirmation sound like that program. Skip the question and the form uses the organization's general voice. This works even with no brand kit.

## When it's used

When you say yes to ftk-start's brand kit question, or when your form request gives the organization's website and you have no kit yet: that site is the kit's starting point. Or directly: pull the branding from this website. Run again when the website has changed.

## What you say

- "Pull the branding from riverbendartsfund.example."
- "Want a brand kit? Yes, use their website."
- "Refresh the brand kit, their site changed."
- "Use our brand kit for this form."
- "Here is our brand kit's link." (or the kit file, attached)
- "What colors and fonts does their site use?"

## Inputs

The organization's main website and the page for the program the form serves.

## Outputs

- A brand kit: logos, colors with where each is used, fonts, styles, every image tagged with its page, and a copy file with the program page's wording.
- A picker, as a file in your project (plus an optional claude.ai artifact), where you choose logo, banner, photos, colors and tone.
- Once you confirm the kit, it is published as an artifact titled **<Organization> brand kit**: a page you can look at, `brand-kit.json` beside it with the same values, and the pictures. It is private to you until you share it, and an update keeps the same link.
- **Nothing is saved as a file in your Salesforce org.** When you say so, the chosen pictures are loaded as public Asset Files in the Asset Library, where Flow Tool Kit's image picker lists them (images already in the org are reused). Only when you say org-wide, the colors, fonts and logo also go into the Form Style defaults (blank fields only, never overwriting). Forms with no style of their own follow them, now and later, like the ones made by hand in Form Builder. A form Claude builds keeps its own colors, fonts and corners, from a kit or from your original. Its logo is the exception: the org's default logo shows on every form that has none of its own, the ones Claude builds too. The one exception is a form you said org-wide for when it was built: its brand is the org's default. The pictures' names differ in every org, so they are kept with the org in `flow-tool-kit.json`, not in the kit. A new org loads them from the kit, not from the website again. When chat cannot load the pictures into the org, Claude says so, changes nothing else, and offers, in order: Claude in Chrome loading them in Salesforce while you watch (when the chat has it), Claude Code loading them with the Salesforce CLI, or the steps to load them by hand, with the exact name each picture needs.

## Where the kit lives

**In the Claude organization of whoever is logged in**, a personal account or a team's. A later chat finds it by its title, or by the link in `flow-tool-kit.json`. With several kits, Claude asks which; with none, it asks for the link or goes on without one. It never looks in the Salesforce org for a kit.

**If Claude can't open your kit, it may be in another Claude organization.** A person can have more than one (a personal account and a team's), and a kit made in one is not seen from the other. Open the kit where it was made, open **The kit file** at the end of the page, select its text and copy it, save it in a file named `brand-kit.json`, and attach that file. The pictures are not in it: attach the ones you need beside it. Claude checks every value in it before using any. An SVG that is more than a drawing (a script, a link to another site) is not used, and Claude asks for a PNG of it.

**Your organization was renamed?** Say so when Claude asks. The kit keeps its link.

| Where | Reads a kit |
| :- | :- |
| claude.ai chat | Yes, found by its title |
| Claude Code | Only when it is signed in to the same Claude organization the kit was made in |
| Cowork | Not tried |

## An org with an older brand kit file

Earlier versions saved the kit in the org, as a private file titled `brand-kit` in the Asset Library. Nothing reads it any more. When Claude sees one, it offers once to bring it into your Claude account: it shows what the file says, and on your yes it becomes the artifact. The file in Salesforce is left as it is; you may delete it (Files, Libraries, Asset Library). It was private, so visitors never saw it.

## How it connects

- **Calls:** Nothing.
- **Called by:** [ftk-start](ftk-start.md). Feeds [form-design](form-design.md), [build-template](build-template.md), [build-email-templates](build-email-templates.md) and [build-site-pages](build-site-pages.md).

## Why it's valuable

A converted form that looks generic is the first thing a client notices. This makes the first draft look like the organization's own site. The Asset Library filing step is a Flow Tool Kit detail that is easy to miss: a deployed image does not show in the picker until it is filed there. A kit is reused on every later form, in any org.

## Where it runs

Claude Code and claude.ai chat. The site crawl is plain Python with no browser. In chat, code execution reaches package managers only by default, so Claude reads the site in Claude in Chrome when the chat has it, or asks you for the logo, one wide photo, the colors and fonts. When the site cannot be reached, Claude recommends that an Owner allow that one site (Organization settings, Capabilities: Package managers and specific domains, the site as `example.org` and `*.example.org`, then a new chat); All domains is not needed. The same goes for a picture on the site that cannot be downloaded. Cowork: not tried.

## Walkthrough demo

All names and data below are invented. Read the lines aloud as a video script: your words, then what Claude says and does, then the result.

**You:** Yes, use Riverbend Arts Fund's website for the brand kit. The grant program page is riverbendartsfund.example/grants.

**Claude:** Reading the site. I found 2 logos, 9 photos, a deep teal (#0F5E63) used for buttons and headings, a warm sand background and a serif heading font. I read these from the stylesheets. Do you want exact colors and fonts from the rendered page? That needs Chrome access.

**You:** No, the stylesheet values are fine.

**Claude:** Here is the picker file. Pick a logo, one banner photo and the tone. The grants page speaks warmly and plainly, so I suggest 'warm, direct, no jargon'.

**You:** Logo 1, banner photo 4, warm and direct.

**Claude:** Riverbend Arts Fund: teal #0F5E63 for buttons, sand background, the serif heading font, logo 1, banner 4, warm and direct. Keep this as your brand kit in Claude (private to you), and use it where? A. This form only (recommended) B. Org-wide C. Keep the kit only D. Change something first.

**You:** A.

**Result.** "Riverbend Arts Fund brand kit" is in your Claude account, with its link. The logo and banner are in the org's Asset Library. Next form, in this org or another, Claude finds the kit in your Claude account, names it and asks whether to use it. A kit somebody shared with you is named as shared and never recommended. A form for another organization never gets it without your yes, and someone signed in to Claude without the kit reads that the form has the plugin's own look.

[Back to all skills](../README.md)
