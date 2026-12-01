# Release Notes

> What changed in each version of the NPSP | Form Template Extension.

## Version 1.1

Released November 28, 2026. Version 1.1.0.1 requires Flow Tool Kit 5.5.0.1 or later.

Install or upgrade with the guided installer: see [Installation](installation.md).

The extension now uses the conversion features that arrived in Flow Tool Kit 5, so an NPSP form converts the same way a standard Flow Tool Kit form does, with NPSP's Households and affiliations on top. Household mode, the people-first order, affiliations, Primary Contact handling and the NPSP email and phone mapping work as they did.

### Form Template Mapping works on NPSP forms

Put a Contact form on a page section, map its fields to Form Submission fields on the **Form Template Mapping** tab, and the NPSP conversion fills those Contact fields. Before, the NPSP Contact engine skipped the mapping step, so mapped Contact fields stayed blank.

A value the NPSP field map already sets is never changed. Leave the Contact's Account Name out of these mappings: the NPSP engine owns the Household link.

Learn more: [Conversion Flows](conversion-flows.md)

### Anonymous surveys work on NPSP forms

An anonymous submission no longer tries to convert a person. The NPSP controller skips the Account, Contact and Lead rules and sends no confirmation email, so no Household is created and the conversion completes.

Before, the NPSP controller still tried to convert Contact 1 from a submission whose names had been cleared. When the template adds respondents to a campaign, the one shared anonymous Lead is linked, as in the standard conversion.

### Each step loads its records in one read

The NPSP controller and both NPSP Contact steps load their records with the **Conversion Setup** action, the same way the packaged conversion flows do since Flow Tool Kit 5.0. Each step looks like the base flow an admin would clone.

### The household log row says what it did

On a household form, the conversion log used to show two rows called **Convert Account**. Only one of them converted an Account. The other was a note that the family's Household had been written onto the submission.

That note now reads **Assign Household** and says what happened: "Household 001... assigned to the submission from Contact 1". The same Household is written onto the submission as before, and the Account rule still updates it next.

## Version 1.0

Released September 20, 2026. The first release: Household mode, organizations and affiliations, Primary Contact handling, and the NPSP email and phone mapping.
