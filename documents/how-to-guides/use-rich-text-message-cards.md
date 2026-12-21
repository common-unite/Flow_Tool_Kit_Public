# Use Rich Text Message Cards

> Turn any Rich Text section into a themed status card (info, warning, error, or success) with a colored left edge, a tinted fill, and a status icon, set it apart with a Highlight rule, or show it as a dismissible alert.

{% hint style="info" %}
**Prerequisites**: A form built in the **Form Builder** with a **Rich Text** section.
{% endhint %}

## What It's For

A Rich Text section normally renders as plain text. With a **Message Variant**, the same section becomes a designed **message card**, useful for validation summaries, callouts, tips, or confirmations. The card's color, left accent edge, and icon are driven entirely by Lightning Design System status tokens, so it matches your org's branding across internal Lightning and Experience Cloud (LWR and Aura) sites.

This video turns a note into Info, Warning, Error and Success cards, then a Highlight rule:

{% embed url="https://vimeo.com/1242113120" %}

## The Variants

| Variant     | Renders as                     |
| ----------- | ------------------------------ |
| **Default** | Plain rich text (no card)      |
| **Info**    | Blue card with an info icon    |
| **Warning** | Amber card with a warning icon |
| **Error**   | Red card with an error icon    |
| **Success** | Green card with a success icon |
| **Highlight** | A brand-colored rule down the left edge, no card, fill or icon |

## Step 1: Add a Rich Text Section

In the Form Builder, use the **Insert New Section** menu (＋) on any section and choose **Rich Text** under _Formatting_.

## Step 2: Pick a Message Variant

Expand the **Section Rich/Plain Text** panel and choose a **Message Variant**. Leave it on **Default** to keep the content as plain rich text.

## Step 3: Write the Message

Use the rich text editor to write your message. A bold first line reads as the card's heading, followed by the body. The text supports rich formatting and resolves merge fields (e.g. `{{FlowToolKit__Contact1_First_Name__c}}`), just like a header.

**Example (Info):**

> **Before you continue** You can save and resume this form anytime. We'll email you a secure link to pick up right where you left off. Fields marked with an asterisk (\*) are required.

![The Info variant rendered on a form](../.gitbook/assets/148-message-variant-info-card.png)

## Highlight

**Highlight** sets a passage apart without making it look like a status message. It draws a single rule in your brand color down the left edge of the text, with no box, fill or icon, so it reads as part of the form rather than as an alert. Use it for a policy, a deadline or a note the reader should not skip, where Info would suggest something is wrong.

![A Highlight passage inside a framed section](https://raw.githubusercontent.com/common-unite/Flow_Tool_Kit_Public/main/documents/screenshots/719-highlight-block.png)

The rule sits on the same edge as the fields, so the text lines up with the inputs below it.

**Form Template page sections** have the same choice. In the page section's **Customize** window, a **Display Text** section's **Message Variant** includes Highlight, and so does **Header Text Variant**, which styles the text shown with a section's header.

## Display as Alert

**Display as Alert** shows a Rich Text section as an alert: the Salesforce Lightning Design System's alert banner, coloured by its type, with the type's icon, your rich text as the message, and an **x** to dismiss it. Use it for a short notice that changes with the situation: a deadline, a missing document, a confirmation. Show different alerts for different situations with the section's normal conditional rules.

1. Expand the **Section Rich/Plain Text** panel and click **Display as Alert**.
2. Choose its **Type**: **Info**, **Success**, **Warning** or **Error**. Info is a blue-grey banner, Success green, Warning yellow with dark text, and Error red, each with its icon.
3. Write the message in the rich text editor. Merge fields work in the message.
4. The alert has no title: put anything it needs to say in the message. Turning the toggle on hides the section header; you can turn a header back on in **Section Header**.

{% hint style="info" %}
**Dismissing only hides the alert for now.** Nothing is saved: the alert shows again the next time the form loads, and when its section's conditions hide it and then show it again.
{% endhint %}

Turn **Display as Alert** off and the section goes back to its Message Variant, exactly as it was. Forms built before this option render as they always have.

**Form Template page sections** have it too. In the page section's **Customize** window, the **Display Text** panel has a **Display As Alert** choice above the **Message Variant**, which is the alert's Type (Highlight and Default show as Info). While it is on, the section header is not drawn; the alert shows the text only.

## Theming

The card takes its accent color from your org's SLDS status tokens: no per-card color settings. Highlight's rule takes the org's or site's brand color (`--lwc-brandPrimary`). Each variant maps to a standard status color (info/warning/error/success), and when a token isn't present in a given runtime it falls back through the Experience Cloud (`--dxp-*`) and Lightning (`--lwc-*`) tokens to a sensible default, so the card looks right everywhere it renders.

{% hint style="success" %}
Because the colors are token-driven, the card automatically matches a branded Experience Cloud site's status palette.
{% endhint %}
