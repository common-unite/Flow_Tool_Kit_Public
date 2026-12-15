"""Checks for the 5.4 video fixtures kept as dev-org seeds.

The nested sheet flow, its guest permission set and record component, and the
Household Sign-Up template were built by hand for the 5.4 before-and-after
videos. These tests pin them as seeds: where each lives, the step that loads
it, that the flow and its access stay in user mode, and that every seed is
create-only, so a dev org that already holds the records is left as it is.

Run with the CumulusCI interpreter from the repo root:
    "$HOME/Library/Application Support/pipx/venvs/cumulusci/bin/python" -m unittest discover -s tasks/tests -t .
"""

import os
import re
import unittest

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
METADATA = "unpackaged/config/regression/metadata"
FLOW = f"{METADATA}/flows/Esc1083_Guest_Form.flow-meta.xml"
PERMISSION_SET = f"{METADATA}/permissionsets/QA_Esc1083_Guest.permissionset-meta.xml"
ESCAPE_SEED = "unpackaged/config/regression/data/qa-escape-nested-sheet.apex"
ESCAPE_GUEST_SEED = "unpackaged/config/regression/data/qa-escape-nested-sheet-guest.apex"
HOUSEHOLD_SEED = "scripts/seed-contact-add-to-account-demo.apex"


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def flow_steps(name):
    with open(os.path.join(ROOT, "cumulusci.yml"), encoding="utf-8") as f:
        return yaml.safe_load(f)["flows"][name]["steps"]


def anon_paths(name):
    return [step.get("options", {}).get("path") for step in flow_steps(name).values() if step.get("task") == "execute_anon"]


class NestedSheetFixture(unittest.TestCase):
    def test_flow_is_a_regression_fixture_in_user_mode(self):
        flow = read(FLOW)
        self.assertIn("<runInMode>DefaultMode</runInMode>", flow, "the fixture flow must never run in system mode")
        self.assertIn("<stringValue>Esc1083_Account_Form_v0</stringValue>", flow, "the flow shows the seeded record component")
        self.assertIn("<isAdditionalPermissionRequiredToRun>true</isAdditionalPermissionRequiredToRun>", flow, "a guest runs it only through QA_Esc1083_Guest")
        self.assertNotRegex(flow, r"<description>[^<]*#\d", "in-org descriptions carry no issue numbers")

    def test_permission_set_grants_only_the_flow(self):
        permission_set = read(PERMISSION_SET)
        self.assertEqual(re.findall(r"<flow>([^<]+)</flow>", permission_set), ["Esc1083_Guest_Form"], "the guest permission set grants the fixture flow and nothing else")
        self.assertNotIn("<objectPermissions>", permission_set, "no object access for the guest")
        self.assertNotIn("<fieldPermissions>", permission_set, "no field access for the guest")

    def test_regression_fixtures_runs_the_seeds_after_the_metadata_deploy(self):
        steps = flow_steps("regression_fixtures")
        metadata_step = next(key for key, step in steps.items() if step.get("options", {}).get("path") == METADATA)
        for seed in (ESCAPE_SEED, ESCAPE_GUEST_SEED):
            seed_step = next(key for key, step in steps.items() if step.get("options", {}).get("path") == seed)
            self.assertLess(float(metadata_step), float(seed_step), f"the permission set and flow must be deployed before {seed} runs")

    def test_component_seed_is_create_only(self):
        seed = read(ESCAPE_SEED)
        self.assertIn("components.isEmpty() ? FlowToolKit.FormComponentImport.createRecordComponent(componentJson)", seed, "an existing component is never rebuilt")
        self.assertNotRegex(seed, r"\bdelete\b", "the seed deletes nothing")

    def test_guest_assignment_is_its_own_transaction(self):
        """A fresh org failed regression_fixtures step 8 with MIXED_DML_OPERATION: the component's records and the guest's
        PermissionSetAssignment were inserted in one anonymous Apex run. The assignment now runs in its own step."""
        self.assertNotRegex(read(ESCAPE_SEED), r"insert new PermissionSetAssignment", "the component seed does no setup DML, so it never mixes with the assignment")
        self.assertNotIn("FormComponentImport", read(ESCAPE_GUEST_SEED), "the assignment seed writes no component records")

    def test_guest_seed_is_create_only_and_assigns_testing_aura_only(self):
        seed = read(ESCAPE_GUEST_SEED)
        self.assertIn("if (assignedCount == 0) insert new PermissionSetAssignment", seed, "an existing assignment is never duplicated")
        self.assertIn("final String SITE_LABEL = 'Testing Aura';", seed, "only the Testing Aura guest holds the permission set")
        self.assertNotRegex(seed, r"\bdelete\b", "the seed deletes nothing")


class HouseholdSignUpFixture(unittest.TestCase):
    def test_dev_org_runs_the_household_seed(self):
        self.assertIn(HOUSEHOLD_SEED, anon_paths("dev_org"), "dev_org seeds the Household Sign-Up fixture")

    def test_household_block_is_create_only(self):
        seed = read(HOUSEHOLD_SEED)
        block = seed[seed.index("// HOUSEHOLD SIGN-UP FIXTURE"):]
        self.assertIn("final String HOUSEHOLD_TEMPLATE_NAME = '1165-add-to-account Household Sign-Up';", block, "the template keeps the name the 1165 takes open")
        self.assertIn("if (householdTemplate.Id == null) insert householdTemplate;", block, "an existing template is never changed")
        self.assertIn("if (seededEmailSet.contains(email)) continue;", block, "an existing submission is never reset")
        self.assertNotRegex(block, r"\b(delete|upsert|update)\b", "the fixture block only inserts what is missing")


if __name__ == "__main__":
    unittest.main()
