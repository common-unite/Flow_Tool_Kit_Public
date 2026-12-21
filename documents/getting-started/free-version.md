# Free Version

> What the free version of Flow Tool Kit includes, and how its Form Submission allowance works.

## Who Runs the Free Version

The free version is set per org by Common-Unite. Sandboxes, scratch orgs and Developer Edition orgs always run without limits, so you can build and demo everything before going live.

## What It Includes

Forms and form components render on these objects:

| Object | |
| --- | --- |
| Account, Contact, Lead, Case, Campaign, Campaign Member | Standard objects |
| Form Submission, Form Template, Form Template Page, Form Template Page Section | Flow Tool Kit objects |
| Hub Request, Hub Acceptance Criterion, Hub Project | Client Hub objects (Common-Unite package) |

The same list applies everywhere a form or component renders: a flow screen, a Form Template page, the **Form (Component)** record form, a Repeater or Table, **Form (Dynamic Repeater)**, a PDF and the Site Design Blocks. It covers metadata forms, record Form Components and custom JSON forms alike.

- **On screen**, a form on any other object shows a message in its place, such as "Opportunity Object Is Not Available Within the Free Version".
- **In a PDF**, a form on any other object prints none of its questions.
- **Site Design Blocks** can be used on pages with no record, and on record pages of the objects above. On a record page of any other object, the block shows a "Not available in free version" notice instead of its content, whether or not it shows the record's fields. This holds for every visitor, including one who cannot read the record.

If a form or block cannot tell whether the free version applies, it tries again a few times. If it still cannot tell, it shows a load error (a block shows nothing), never the form, and the browser console says why.

### Building in the free version

The Form Builder offers Account, Contact, Case and Lead for a new record Form Component or a custom JSON form, and **More objects...** lists only those four. A component already built on another object above still opens, saves and renders.

## Form Submission Allowance

A free org can create a set number of Form Submissions in each window.

| | Allowance | Window |
| --- | --- | --- |
| **Default** | 25 Form Submissions | Each calendar month, from 12:00 AM on the 1st to midnight at the end of the last day |
| **Annual allowance** (granted on request) | The number granted, often 100 | The org's fiscal year, from 12:00 AM on its first day to midnight at the end of its last day |

When an annual allowance is granted, it replaces the monthly one. Contact Common-Unite support to ask for one. Both windows follow the org's time zone and its fiscal year settings, standard or custom.

### What counts

- **A submission counts when it is created**, whether or not it is ever submitted. Autosave and Save Progress count once, when they first create the record; resuming or submitting later does not count again.
- **Pre-fill templates never count.**
- **Rows from tables, repeaters and section flows never count.** These are the related records a form creates under its main submission.
- **Client Hub forms never count.** A Hub Request, Hub Acceptance Criterion or Hub Project form saves the Hub record itself, never a Form Submission.
- **Deleting submissions does not give the allowance back.** The count is kept separately from the records.

### When the allowance is used up

Creating another Form Submission fails with a message that names the limit, for example "Flow Tool Kit limit: the free version allows 25 Form Submissions per month. Contact support to increase your limit." The count starts again at zero when the next window begins, or when an annual allowance is granted or removed.

{% hint style="info" %}
The count updates a few seconds after each submission is saved. Two submissions saved at the same moment can both be accepted when only one remains in the allowance.
{% endhint %}

## Related

* [Installation](installation.md)
* [Permission Sets](permission-sets.md)
