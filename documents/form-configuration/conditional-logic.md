# Conditional Logic

> Show or hide form sections and fields dynamically based on field values, user properties, device size, and custom permissions.

## Overview

Conditional Logic lets you control when sections and fields are visible on your forms. Define rules like "show the Spouse section when Marital Status equals Married" or "hide the Admin Notes field for guest users", all configured in Form Builder with no code required.

Rules are stored as Custom Metadata Types (Form\_Conditional\_Logic\_\_mdt and Form\_Conditional\_Logic\_Condition\_\_mdt) and evaluated in real-time as users fill out the form. When a condition is met, the target section or field appears; when it's not met, the target hides.

## Where to Configure

* **Form Builder**: the primary place to create and manage conditional logic rules
* **Custom Metadata Types**: advanced users can create records directly, but Form Builder is recommended

## Quick Start

![Conditional logic configuration in Form Builder](../.gitbook/assets/conditional-logic-config.png)

1. **Open Form Builder**: Navigate to your form in the Form Builder tab.
2. **Select a Section or Field**: Click the section or field you want to conditionally show/hide.
3. **Add Conditional Logic**: In the properties panel, add a conditional logic rule.
4. **Define Conditions**: Specify the field to watch, the operator (equals, not equals, contains, etc.), and the value to match.
5. **Save**: Save the form. The condition is now active at runtime.

![Conditional logic toggling fields in real-time](../.gitbook/assets/conditional-logic-toggle.gif)

## How Conditions Work

### Condition Structure

Each conditional logic rule (`Form_Conditional_Logic__mdt`) contains one or more conditions (`Form_Conditional_Logic_Condition__mdt`). Conditions are evaluated based on the rule's logic type (AND/OR).

### Condition Properties

| Field               | Type             | Required | Description                              |
| ------------------- | ---------------- | -------- | ---------------------------------------- |
| `fieldName__c`      | EntityParticle   | Yes      | The field whose value to evaluate        |
| `Object__c`         | EntityDefinition | Yes      | The object the field belongs to          |
| `value__c`          | Text (255)       | No       | The value to compare against             |
| `position__c`       | Number           | Yes      | Evaluation order (default: 1)            |
| `UserValidation__c` | Picklist         | No       | User-based condition type (see below)    |
| `config__c`         | LongTextArea     | No       | JSON with operator and advanced settings |

### Field-Based Conditions

The most common type. Evaluate a field's value on the current record:

* **Equals**: Show section when `Industry` equals `Technology`
* **Not Equals**: Show field when `Status__c` is not `Closed`
* **Contains**: Show section when `Description` contains `urgent`
* **Is Blank / Is Not Blank**: Show fields when a value is present or absent
* **Greater Than / Less Than**: Show section when `Amount` is greater than 10000, or when `End_Date__c` is before a date

### Dates, Today and Now

On a Date or Date/Time field, **Value** offers:

| Choice | What it compares with |
| --- | --- |
| **Today** (Date fields) | The current day |
| **Now** (Date/Time fields) | The current moment |
| **A specific date** | The date you pick |

In the box beside **Today**, type a number of days: 30 means 30 days ahead, -7 means 7 days ago. Beside **Now** the box counts hours: 3 means 3 hours from now, so a block can hide 3 hours before a start time; for days, multiply by 24. Today and Now are worked out each time the page loads, so the rule stays right without an edit.

The same choice is in the page and section rules of a Form Template, the **Visibility** rules of components on a site page, and the query filters of a Form (Dynamic Repeater).

* **Whose day:** the Salesforce time zone of the person viewing the page. For a visitor who is not signed in, it is the time zone of the site's guest user, which an admin sets on that user. Pre-filled Today and Now values follow the same rule.
* **Blank dates:** a blank date is never before or after anything. Use **Is Blank** to check for one.
* **Equals:** Now is not offered with Equals, because it is an exact moment. Today works with Equals on a Date field.

### Initial and blank values

`CHANGED` compares the current answer with the value the form received when it first loaded the record. Returning to that starting value makes the condition false again. It does not mean that the respondent has ever edited the field.

`DOESNOTCONTAIN` requires a nonblank answer. A blank answer does not satisfy it.

| Condition | Starting value | Current answer | Result |
| --- | --- | --- | --- |
| CHANGED | blank | blank | False |
| CHANGED | blank | Any answer | True |
| CHANGED | start | start2 | True |
| CHANGED | start | start | False |
| DOESNOTCONTAIN `show` | Any | blank | False |
| DOESNOTCONTAIN `show` | Any | other | True |
| DOESNOTCONTAIN `show` | Any | show more | False |

### User-Based Conditions

Evaluate properties of the current user instead of field values:

| UserValidation\_\_c Value | What It Checks                                    |
| ------------------------- | ------------------------------------------------- |
| `DeviceSize`              | The width the form has: Mobile (480 px or less), Tablet (up to 768 px) or Desktop. A Repeater row or a Table's New and Edit form reads the width of its Repeater or Table. Checked once, when the form loads: resizing the window or turning a phone afterwards does not change which questions it shows |
| `LanguageLocaleKey`       | User's language locale                            |
| `IsGuest`                 | Whether the user is a guest/unauthenticated user  |
| `Profile`                 | User's Profile name                               |
| `Role`                    | User's Role name                                  |
| `IsNew`                   | Whether the record is new (no Id)                 |
| `CustomPermission`        | Whether the user has a specific custom permission |

For a site visitor who is not signed in, `Profile` and `Role` both read as `Guest`, so every rule compares normally: `Profile` equals `Guest` is true for a visitor, and `Profile` equals a staff profile is false. Use `Guest` as the value, not the site's guest user profile name. For a signed-in user, `Profile` and `Role` are the user's own profile and role names. `IsGuest` still works on its own for any rule about visitors.

### Logic Combinations

* **AND**: ALL conditions must be true for the section/field to show
* **OR**: ANY condition being true causes the section/field to show

## Applying Conditional Logic

### To a Section

Assign a `Form_Conditional_Logic__mdt` record to the section's `conditionalLogic__c` field. The entire section (including all its fields) shows/hides based on the rule.

### To a Field

Assign a `Form_Conditional_Logic__mdt` record to the field's `conditionalLogic__c` field. Only that specific field shows/hides.

### Cascading Effects

When a section is hidden, all fields within it are also hidden, regardless of individual field conditions. Field-level conditions only apply when the parent section is visible.

## Works With

| Component          | Integration                                                       |
| ------------------ | ----------------------------------------------------------------- |
| **Flow Form**      | Evaluates conditions in real-time as users interact with the form |
| **Data Table**     | Conditional logic applies to table form modals (edit/new)         |
| **Form Builder**   | Create and manage all conditional logic rules                     |
| **Form Templates** | Conditions work within template pages and sections                |

## Common Patterns

### 1. Dependent Fields

Show "Spouse Name" and "Spouse Email" fields when "Marital Status" picklist equals "Married" or "Domestic Partnership".

### 2. Role-Based Sections

Show an "Internal Notes" section only when the user's Role contains "Manager". Guest users and standard users never see it.

### 3. Progressive Disclosure

Show additional detail fields only after the user fills in key fields. For example, show "Shipping Address" section only when "Ship to Different Address" checkbox is checked.

### 4. Device-Responsive Forms

Hide complex sections on phone-sized screens using the `DeviceSize` user validation. Show a simplified mobile section instead.

### 5. New vs Edit Forms

Use `IsNew` to show a "Welcome" section only for new record creation, and an "Edit History" section only for existing records.

## Tips & Considerations

* **Real-Time Evaluation**: Conditions evaluate as the user types/selects values. There's no delay; visibility changes are instant.
* **Hidden Field Values**: When a rule hides a field, its value is cleared: the record the form sends leaves it out, so it saves blank. The form keeps the answer, and it comes back if the field shows again.
  * **The same field shown elsewhere in one form keeps its value.** If the field is still on show in another place in the same form component, in another section of the same Form Template, or on a Form Template page still on show, nothing is cleared.
  * **The same field in two components: hiding it in one clears it in both.** When two separate form components on one screen ask the same field and a rule hides it in one, the other component clears it too, and its box on screen goes blank. A checkbox there unticks, and is saved as unchecked if it had a value. A Yes or No choice there clears to no answer, so a required one asks again. If the value must stay, do not put both components on the same screen.
  * **A form component the flow hides clears its answers.** When a flow's component visibility hides a whole form component, its answers clear, including the same fields in other components on the screen. Moving to the next screen clears nothing. A form shown inside another component, such as a lookup field shown as a form for its record, keeps what was typed when that component closes, so its auto-save still saves a change typed just before Next.
  * **The same field on two Flow screens.** Hiding it on a later screen clears it from that screen's record output only. What an earlier screen collected stays in the flow, so choose which record the flow saves. To carry the cleared value along, have the flow always move forward instead of using Previous: a [Form (Buttons)](../screen-components/custom-buttons.md) button's value and a Decision can send the person to any screen, an earlier one included, and each screen's form takes the record the last screen output.
* **Multiple Conditions**: You can combine field-based and user-based conditions in the same rule. All must pass for AND logic; any must pass for OR logic.
* **Performance**: Conditional logic evaluation is client-side and fast. Even forms with many rules evaluate instantly.
* **Testing**: Use Form Builder's preview to test conditional logic before deploying to your Flow. Change field values to verify sections/fields show and hide as expected.
* **Operators in Config**: Operators (equals, not equals, contains, etc.) are stored in the `config__c` JSON field. Form Builder manages this automatically.
* **Rules on a Missing Field**: A form copied from another org can carry a rule on a field this org does not have. The form skips that whole rule (its field or section shows as if it had no rule), keeps the section's other rules working, and logs a browser console warning naming the rule and the missing field. To fix it, open the form in Form Builder and point the rule at a field this org has, or create the missing field. Form Builder saves such a form as it is, so you can edit and save the rest of it first; the rule keeps its field name and stays skipped until that field exists here or the rule tests a field this org has.
