# Upgrading Package Versions

> How to upgrade Flow Tool Kit to a new version: what to check and post-upgrade steps.

## Overview

Flow Tool Kit is a managed package installed from AppExchange. When a new version is released, you upgrade the package to get new features, bug fixes, and improvements. Your form configurations (CMDT records) are preserved during upgrades; they're your data, not the package's.

## Pre-Upgrade Checklist

1. **Read the release notes**: check the release notes for the version you're upgrading to (the latest is [Release 5.4](../release-notes/release-5.4.md); [What's New](../welcome/whats-new.md) lists every recent version). Look for:
   - Breaking changes or deprecated features
   - New features that require configuration
   - New permission set entries
2. **Upgrade in sandbox first**: install the new version in a sandbox and test your forms before upgrading production.
3. **Back up your CMDT records**: retrieve your form metadata via SFDX as a safety net.

## Upgrade Steps

The [Common-Unite install page](https://install.common-unite.com/products) upgrades to the current release (5.4.0.2) and runs the setup steps for you. To upgrade from AppExchange instead:

1. Go to the [Flow Tool Kit AppExchange listing](https://appexchange.salesforce.com/appxListingDetail?listingId=a0N4V00000HC4zCUAT).
2. Click **Get It Now** and select the org to upgrade.
3. Follow the installation prompts.
4. Wait for the upgrade to complete (you'll receive an email).

## Post-Upgrade Steps

### 0. LWR sites: publish every site

Using LWR sites? Publish your site after upgrading so it picks up the latest package code from the LWR cache. [LWR Sites: Setup and Considerations](../experience-cloud/lwr-site-component-support.md) explains why, and what a site needs in its footer for Flow Tool Kit forms to render. Aura sites and Lightning pages need no publish.

### 1. Verify Permission Sets

New versions may add Apex classes, objects, or fields that need to be in permission sets:

1. Go to **Setup → Permission Sets**.
2. Open each Flow Tool Kit permission set (Admin, Manager, Flow User).
3. Verify they have the latest entries; the managed package update should handle this automatically.

### 2. Clear Form Cache and Re-Warm

After upgrading, clear the form cache so the new package code reads fresh metadata:

Open **Form Builder** and click **Reset Form Cache**. The button requires the **Form Component Admin** custom permission.

An upgrade also discards every warmed screen flow in the org, because the components themselves are replaced. The Reset Form Cache button re-warms them as part of the same job. If you upgraded during business hours and did not use the button, run this from Developer Console → Execute Anonymous so your next visitor does not pay the full cold start:

```apex
FlowToolKit.CacheFlowController.resetFlowCache();
```

See [Schedule Flow Cache Warming](../how-to-guides/schedule-flow-cache-warming.md) for the daily job that keeps this from being a manual step.

### 3. Test Your Forms

1. Open **Form Builder**; verify it loads without errors.
2. Run a Flow with your forms; verify rendering, validation, and submission.
3. If using Experience Cloud, test public-facing forms.
4. If using Form Templates, test multi-page form navigation and submission.
5. If every form fails with `No apex action available for FlowToolKit.Form_Controller.getForm`, compile the org's Apex: Setup → **Apex Classes** → **Compile all classes**. Rare, and most likely in a developer, developer pro or partial copy sandbox. See [the troubleshooting entry](../faq-troubleshooting/troubleshooting.md).

### 4. Check for New Features

Review the release notes for new features you may want to enable:
- New component properties
- New invocable actions
- New configuration options

## Troubleshooting Upgrades

| Issue | Fix |
|-------|-----|
| Every form fails with "No apex action available for FlowToolKit.Form_Controller.getForm" | Setup → Apex Classes → **Compile all classes**. See [the troubleshooting entry](../faq-troubleshooting/troubleshooting.md) for why it happens |
| "Insufficient access" errors after upgrade | Re-check permission set assignments; new classes may have been added |
| Forms look different after upgrade | Clear browser cache (Cmd+Shift+R / Ctrl+Shift+R), then **Reset Form Cache** in Form Builder |
| First form load is very slow after upgrade | Expected - the upgrade re-colds every flow. Re-warm as in step 2 |
| New features not appearing | Verify the upgrade completed successfully in Setup → Installed Packages |
| Flows with Flow Tool Kit components won't save | A new required property may have been added; check release notes |

### Orgs upgraded from version 3

This applies only to a few very old orgs that went straight from a 3.x version to a current one. Most orgs never had these leftover fields and can skip it.

How to tell your org is one of them:

- After you press **Reset Form Cache**, components lose their settings: section titles show "New Section", and widths, labels and display settings go back to their defaults.
- Or, in **Setup → Custom Metadata Types → Form Conditional Logic**, you see fields such as `customLogic` or `conditionType`, or a validation rule named `Custom_Logic_Required_When_Type`.

**If you see either, message us in our [Slack community](https://common-unite.my.site.com/slack) (or email support@common-unite.com if you'd rather keep it private) and we'll clean up your org for free.** Until then, avoid pressing Reset Form Cache.

Why it happens: a version 3 install created fields that later versions no longer use, on **Form**, **Form Section**, **Form Field** and **Form Conditional Logic**. An upgrade cannot remove fields from your org, so they stay behind, and Reset Form Cache reads their old default values in place of each form's own settings. The fields named above are examples; a full cleanup removes all of them at once, which is why we do it with you. Once they are gone, Reset Form Cache keeps your settings.

{% hint style="info" %}
**Version compatibility**: Flow Tool Kit maintains backward compatibility across versions. Your existing forms should work without changes after upgrading. If something breaks, check the release notes for known issues.
{% endhint %}

{% hint style="info" %}
**Need a hand?** Ask questions in our [Slack community](https://common-unite.my.site.com/slack), or book a spot in our [daily office hours](https://calendly.com/common-unite/daily-office-hours).
{% endhint %}

## Related Pages

- [Release Notes](../release-notes/release-3.211.md): version history
- [Installation](../getting-started/installation.md): first-time installation
- [Deployment Overview](deployment-overview.md): deploying form metadata
