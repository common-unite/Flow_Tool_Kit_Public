# Release 5.7

{% hint style="info" %}
**Install or upgrade:** get the latest release from the [Common-Unite install page](https://install.common-unite.com/products).

**Questions?** Ask in our [Slack community](https://common-unite.my.site.com/slack), or book a spot in our [daily office hours](https://calendly.com/common-unite/daily-office-hours).
{% endhint %}

## New features

### Limit the record types a form offers, from the Form Builder

{% embed url="https://vimeo.com/1252072731" %}

Before and after, on video: [Limit the record types a form offers](https://vimeo.com/1252072731).

In the Form Builder, a Record Type question shown as a picklist or radio has **Override Available Picklist Options**, with Excluded and Included lists. Before this release both lists were always empty for Record Type, and nothing saved there reached the form.

Now:

- The Excluded and Included lists hold the object's active record types, the same ones the Form Preview shows. The Master record type is never listed.
- Move a record type to Excluded and the form stops offering it. The order of the Included list is the order of the options.
- This works wherever the form runs: in a Flow screen, on a record form such as a New or Edit override, and on a Form Template, site guests included.
- A user only ever sees Included record types they have access to. In a Flow screen, the admin still passes the record types in; the Included list then narrows them.
- With nothing saved, the form offers every record type the user can use, as before.
- Rules on Record Type keep working as before.

Each choice is saved by the record type's API name (DeveloperName), so a form moved to another org keeps its list.

Why it matters: one object can have record types that a given form should never offer, for example an internal-only type on a public form, and the admin can now say so in the Form Builder without a Flow.

Learn more: [Override New and Edit with a Form: Objects with Record Types](../how-to-guides/override-new-and-edit-with-a-form.md#objects-with-record-types).

## Bug fixes

### The record type picked on New now reaches the form

{% embed url="https://vimeo.com/1252062759" %}

Before and after, on video: [The record type picked on New now reaches the form](https://vimeo.com/1252062759).

When a Flow Tool Kit form replaces the **New** button on an object with record types, Salesforce first asks the user to pick a record type. Before this fix the form ignored that choice: its Record Type question showed no options, the new record did not start on the chosen record type, and conditional rules on Record Type never ran.

Now:

- The Record Type question lists every record type the user can use. The Master record type is never listed.
- A new record starts on the record type picked in the New window, so its option is already selected.
- Rules on Record Type, such as "show Amendment Reason when Record Type is Amendment", apply as soon as the form opens and follow every change.

The same options now reach a Record Type question on a Form Template page, apart from the Pre-fill Template record type. Forms in Flow work as before.

Why it matters: one override form can serve every record type of an object, showing the right fields for each through conditional rules. To use it, add the Record Type field to the object's default override form, for example as a Radio Picklist, and add rules on it as needed.

Learn more: [Override New and Edit with a Form: Objects with Record Types](../how-to-guides/override-new-and-edit-with-a-form.md#objects-with-record-types).

### A Form Component set to Review stays in the Form Builder's list

{% embed url="https://vimeo.com/1252050514" %}

Before and after, on video: [A Form Component set to Review stays in the Form Builder's list](https://vimeo.com/1252050514).

When a Form Component's **Form Component Display Type** was set to **Review** and saved, it disappeared from the Form Builder's **Select Form Component** window, so it could no longer be found or opened there for editing. The form itself kept working: it still rendered, and a lookup field's Form Component picker still found it.

Now Review Form Components are listed in the Select Form Component window like every other display type, and open for editing. The Table Builder still lists only table Form Components. Review Form Components saved before the upgrade appear in the list again as soon as the package is upgraded.

---

Using LWR sites? [Publish your site after upgrading](https://common-unite.gitbook.io/flow-tool-kit-or-form-and-table-builder/experience-cloud/lwr-site-component-support) so it picks up the latest package code from the LWR cache.
