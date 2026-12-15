"""Checks that a dev org built from master has a complete test rig.

A fresh org built with `cci flow run dev_org` failed its Chrome checks on its own
rig, not on product code: the Testing LWR home page named a Form Template Id and
three flows from another org, the Survey Section conditions demo seed needed a
catalog copy only one old org had, and the guest resave fixture could copy a
section in component mode and kept the page's default section. The nested sheet
fixture's mixed DML is pinned in test_video_fixture_seeds.py.

Run with the CumulusCI interpreter from the repo root:
    "$HOME/Library/Application Support/pipx/venvs/cumulusci/bin/python" -m unittest discover -s tasks/tests -t .
"""

import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LWR_HOME = "scratch-org/showcase/digitalExperiences/site/Testing_LWR1/sfdc_cms__view/home/content.json"
SURVEY_SEED = "scripts/seed-survey-section-conditions-1189.apex"
RESAVE_SEED = "unpackaged/config/regression/data/qa-guest-resave-template.apex"
SALESFORCE_ID = re.compile(r"^[a-zA-Z0-9]{15}([a-zA-Z0-9]{3})?$")


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def components(node):
    """Every component in a site view, depth first."""
    if isinstance(node, dict):
        if node.get("type") == "component":
            yield node
        for child in node.get("children", []):
            yield from components(child)


class FreshDevOrgRig(unittest.TestCase):
    def test_testing_lwr_home_shows_the_template_the_url_names(self):
        home = json.loads(read(LWR_HOME))
        found = list(components(home["contentBody"]["component"]))
        forms = [c for c in found if c["definition"] == "FlowToolKit:formTemplate"]
        self.assertEqual(len(forms), 1, "the home page holds one Form Template component")
        self.assertEqual(forms[0]["attributes"]["recordId"], "{!recordId}", "the form reads ?recordId= from the URL, so every scenario opens its own template")
        for component in found:
            for value in component.get("attributes", {}).values():
                self.assertFalse(isinstance(value, str) and SALESFORCE_ID.match(value) and value[:3] == "a0F", f"no record Id from another org on the page: {value}")
        self.assertNotIn("FlowToolKit:customFlowDynamicDisplay", [c["definition"] for c in found], "no flow a fresh org lacks is pinned on the page")
        self.assertIn("FlowToolKit:flowToolKitLwrSupport", [c["definition"] for c in found], "the page carries the LWR support component it passed with")

    def test_survey_section_seed_makes_its_own_source(self):
        seed = read(SURVEY_SEED)
        self.assertNotIn("Volunteer Feedback Survey 4", seed, "the seed never needs one org's numbered catalog copy")
        self.assertNotRegex(seed, r"FTKC_NP02_\w+_[a-z0-9]{8}_v0", "the seed never names one install's component suffix")
        self.assertIn("FormTemplateCatalogInstaller.createTemplate(catalogKey, check.digest)", seed, "a fresh org gets the catalog template through the catalog's own Use")
        self.assertIn("if (pilotPageId == null)", seed, "an org that already has a catalog copy reuses it")
        self.assertIn("section.Survey_Section__c = String.valueOf(section.FormQualifiedApiName__c).startsWith(FOLLOW_UP_PREFIX);", seed, "only the follow-up's section is a Survey Section, the shape the guest probe checks")

    def test_guest_resave_copies_a_plain_field_set_section(self):
        seed = read(RESAVE_SEED)
        self.assertIn("WHERE Component_Type__c = \\'Field Set\\' AND Form_Component__c = null ORDER BY CreatedDate LIMIT 1", seed, "the source is the oldest Field Set section with no component, the same in every org")
        helper = seed[seed.index("void applyFixtureSection"):seed.index("void deleteOtherSections")]
        self.assertIn("section.Form_Component__c = null;", helper, "the copy drops the source's component, which would show instead of QA_Guest_Resave")
        self.assertIn("section.FormConfigJSON__c = null;", helper, "the copy drops the source's stored config")
        self.assertIn("'Header_Subtitle__c'", helper, "the copy drops the source's header")

    def test_guest_resave_repairs_on_rerun_and_keeps_one_section(self):
        seed = read(RESAVE_SEED)
        rerun = seed[seed.index("if (!existing.isEmpty())"):seed.index("} else {")]
        fresh = seed[seed.index("} else {"):]
        for branch, name in ((rerun, "the rerun"), (fresh, "the first run")):
            self.assertIn("applyFixtureSection(", branch, f"{name} sets the section to the fixture's form")
            self.assertIn("deleteOtherSections(", branch, f"{name} removes the default section a new page gets")


if __name__ == "__main__":
    unittest.main()
