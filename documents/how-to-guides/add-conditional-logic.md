# Add Conditional Logic

> Show or hide fields and sections based on field values, user attributes, or device type.

{% hint style="info" %}
**Prerequisites**: A form created in Form Builder. See [Build a Form](build-a-form.md) if you haven't created one yet.
{% endhint %}

## Video Walkthrough

{% embed url="https://vimeo.com/763562561" %}

## Overview

Conditional logic lets you create dynamic forms that respond to user input. Common examples:

* Show "Spouse Name" when Marital Status = "Married"
* Show "Other Reason" when Reason = "Other"
* Hide admin-only fields from non-admin users
* Show different sections based on the selected record type

## Step 1: Open Your Form in Form Builder

Navigate to the **Form Builder** tab and open the form you want to add conditional logic to.

## Step 2: Select the Target

Click the **field** or **section** you want to conditionally show or hide. The properties panel opens on the right.

## Step 3: Add a Conditional Logic Rule

![Conditional logic toggling in real-time](../.gitbook/assets/conditional-logic-toggle.gif)

1. In the properties panel, find the **Conditional Logic** section.
2. Click **Add Condition**.
3. Configure the condition:

| Setting      | Description                             | Example                                      |
| ------------ | --------------------------------------- | -------------------------------------------- |
| **Field**    | The field whose value triggers the rule | Marital Status                               |
| **Operator** | How to compare the value                | Equals, Not Equals, Contains, Is Blank, etc. |
| **Value**    | The value to match against              | "Married"                                    |

## Step 4: Combine Multiple Conditions (Optional)

If you need more than one condition:

1. Click **Add Condition** again to add more conditions.
2. Set the **Logic Type**:
   * **AND**: all conditions must be true (more restrictive)
   * **OR**: any one condition must be true (more permissive)

**Example (AND logic)**: Show "Emergency Contact" section when Status = "Active" AND Department = "Field Operations"

**Example (OR logic)**: Show "Details" field when Category = "Other" OR Category = "Custom"

## Step 5: Save and Test

1. Click **Save** in Form Builder.
2. Open your Flow and run/debug it.
3. Change the controlling field value and verify the target shows/hides correctly.

## Types of Conditions

### Field-Based Conditions

The most common type: the target is shown/hidden based on another field's value on the same form.

| Operator     | Description        | Example                       |
| ------------ | ------------------ | ----------------------------- |
| Equals       | Exact match        | Status = "Active"             |
| Not Equals   | Anything except    | Priority ≠ "Low"              |
| Contains     | Substring match    | Description contains "urgent" |
| Is Blank     | Field has no value | Email is blank                |
| Is Not Blank | Field has a value  | Phone is not blank            |
| Greater Than | Number or date comparison | Amount > 1000, or End Date > [Today](../form-configuration/conditional-logic.md#dates-today-and-now) |
| Less Than    | Numeric comparison | Age < 18                      |

### User-Based Conditions

Show/hide based on who is filling out the form:

| Condition             | Description                                             |
| --------------------- | ------------------------------------------------------- |
| **Is Guest**          | Show or hide for site visitors who are not signed in    |
| **Profile**           | Show for specific profiles (e.g., System Administrator) |
| **Role**              | Show for specific roles                                 |
| **Custom Permission** | Show for users with a specific custom permission        |
| **Device**            | Show on desktop only, mobile only, or both              |

{% hint style="info" %}
**Tip**: User-based conditions are great for showing admin-only fields (like internal notes) without creating separate forms. One form serves all audiences.
{% endhint %}

{% hint style="warning" %}
**A site visitor's Profile and Role both read as Guest.** For a site visitor who is not signed in, on a form's fields and sections, a Form Template's pages and sections, a component's Visibility rule and a Site Design Block, User Profile and User Role both read as the word **Guest**, so every rule compares normally. User Profile **Equals** "Guest" shows to visitors, and User Profile **Equals** "System Administrator" stays hidden from them. Use Guest as the value, not the site's guest user profile name. **Is Guest Is True** and **Is Guest Is False** still work too.
{% endhint %}

## Section vs. Field Conditional Logic

| Level       | When to Use                                                                         |
| ----------- | ----------------------------------------------------------------------------------- |
| **Section** | Hide an entire group of related fields at once (e.g., "Spouse Information" section) |
| **Field**   | Hide a single field while keeping the rest of the section visible                   |

{% hint style="warning" %}
**The controlling field must be on the same form.** Conditional logic evaluates fields on the current form only. You cannot reference fields from other screen components or flow variables.
{% endhint %}

## Common Patterns

### "Other" Free-Text Field

Show a text field when a picklist value is "Other":

* Target: "Other Reason" text field
* Condition: Reason field **Equals** "Other"

### Progressive Disclosure

Show additional fields after a user makes a key selection:

* Target: "Policy Details" section
* Condition: Has Existing Policy **Equals** "Yes"

### Role-Based Fields

Show internal fields only for staff:

* Target: "Internal Notes" field
* Condition: User Profile **Equals** "System Administrator"

A page or section of a Form Template with a User Profile or User Role rule stays hidden until Salesforce says who the user is, then is decided. On a site, a guest's Profile and Role for a page rule both read as Guest. If that answer never arrives, the page stays hidden and the browser console says why.

For a field only staff should see on a public form, the safest rule is **Is Guest Is False**, or a rule on the staff profile, which a site visitor (Profile Guest) never matches.

## Troubleshooting

| Issue                | Fix                                                                          |
| -------------------- | ---------------------------------------------------------------------------- |
| Condition not firing | Check the field API name (not label) and value case sensitivity              |
| Field always hidden  | Check if AND logic requires conditions that can't all be true simultaneously |
| Changes not visible  | Clear form cache: **Reset Form Cache** in Form Builder                      |

## Related Pages

* [Conditional Logic Reference](../form-configuration/conditional-logic.md): all operators, properties, and advanced configuration
* [Build a Form](build-a-form.md): create a form from scratch
* [Form Builder Reference](../screen-components/form-builder.md): full editor documentation
