# Release Notes

> What changed in each version of the NPC | Form Template Extension.

## Version 1.6

Released November 28, 2026. Version 1.6.0.1 requires Flow Tool Kit 5.5.0.1 or later.

Install or upgrade: see [Installation](installation.md).

The extension now works the way the packaged conversion flows do since Flow Tool Kit 5.0.

### Form Template Mapping reaches Households and people

A page section on an Account form, mapped on the **Form Template Mapping** tab, now fills the Household or organization the form creates. A section applied to All Accounts also fills each Person Account. A value the conversion already set is never changed.

Learn more: [Conversion Flows](conversion-flows.md)

### Anonymous submissions stay anonymous

A submission with Anonymous checked no longer creates a Household, a Person Account or a Lead, and gets no confirmation email. When the template adds people to a campaign, the response is linked to the one shared anonymous Lead, the same as in the base package.

### People use the record type you choose

The template's **Contact (Record Type)** now picks the Person Account record type each person gets, including your own person record types. **-- Use Default --** uses the org's default person record type, so a template left on that value with Contact rules on now converts people.

Before, people were converted only when the value was exactly PersonAccount, and were skipped without a word otherwise. A value that is not a Person Account record type now stops that person with a clear Error in the Conversion Log. A returning person keeps the record type they have.

### Matching rules do what you select

The Person Account matching rules are added only when the record being saved is a Person Account. Rule names are compared whole, so a custom rule such as `NPC_Person_Account_Match_Custom` no longer stops a returning person from being found.

### Each step loads its records in one read

Every NPC step flow starts with the packaged **Conversion Setup** action, so each step loads its records in one go and looks like the base flow an admin would clone. The Account step now logs a clear configuration error when the template has no Account rule.

### The household log row says what it did

When a returning family's Household is found, the conversion log used to show two rows called **Convert Account**. Only one of them converted an Account. The other was a note that the Household had been written onto the submission.

That note now reads **Assign Household** and says what happened: "Existing Household 001... matched and assigned to the submission". The same Household is written onto the submission as before, and the Account rule still updates it next.

## Earlier versions

Versions 1.0 to 1.5 were released on September 1 and 2, 2026, on Flow Tool Kit 4.
