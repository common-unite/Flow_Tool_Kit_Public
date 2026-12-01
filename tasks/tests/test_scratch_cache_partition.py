"""Checks for the scratch-org cache allocation step (allocate_scratch_cache).

A managed install of Flow Tool Kit arrives in a scratch org with 0 MB on the
FormComponents cache partition, so every form load misses the cache. These
tests pin the step that gives it 3 MB: the task, the allocation file, where
the step runs, and that no customer install plan ever runs it.

Run with the CumulusCI interpreter from the repo root:
    "$HOME/Library/Application Support/pipx/venvs/cumulusci/bin/python" -m unittest discover -s tasks/tests -t .
"""

import os
import unittest

import yaml
from cumulusci.utils import inject_namespace
from cumulusci.utils.xml.metadata_tree import parse

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TASK = "allocate_scratch_cache"
FOLDER = "unpackaged/scratch-cache-partition"
PARTITION_FILE = "cachePartitions/___NAMESPACE___FormComponents.cachePartition-meta.xml"
FLOWS_THAT_ALLOCATE = ["npsp_subscriber_org", "npc_subscriber_org", "perf_baseline_org"]


def load_config():
    with open(os.path.join(ROOT, "cumulusci.yml")) as f:
        return yaml.safe_load(f)


def ordered_steps(flow):
    return [flow["steps"][k] for k in sorted(flow["steps"], key=float)]


class TestScratchCachePartition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = load_config()

    def test_task_deploys_the_allocation_folder(self):
        task = self.config["tasks"][TASK]
        self.assertEqual(task["class_path"], "cumulusci.tasks.salesforce.Deploy")
        self.assertEqual(task["options"]["path"], FOLDER)

    def test_organization_cache_gets_3_mb_of_partner_capacity(self):
        tree = parse(os.path.join(ROOT, FOLDER, PARTITION_FILE))
        types = {t.cacheType.text: t for t in tree.findall("platformCachePartitionTypes")}
        org = types["Organization"]
        self.assertEqual(org.allocatedCapacity.text, "3")
        self.assertEqual(org.allocatedPartnerCapacity.text, "3")
        self.assertEqual(org.allocatedPurchasedCapacity.text, "0")
        self.assertEqual(org.allocatedTrialCapacity.text, "0")
        self.assertEqual(types["Session"].allocatedCapacity.text, "0")

    def test_filename_resolves_to_the_installed_partition(self):
        name, _ = inject_namespace(PARTITION_FILE, "", namespace="FlowToolKit", managed=True)
        self.assertEqual(name, "cachePartitions/FlowToolKit__FormComponents.cachePartition-meta.xml")

    def test_step_runs_right_after_the_managed_install(self):
        for flow_name in FLOWS_THAT_ALLOCATE:
            with self.subTest(flow=flow_name):
                tasks = [s.get("task") or s.get("flow") for s in ordered_steps(self.config["flows"][flow_name])]
                self.assertIn(TASK, tasks)
                self.assertEqual(tasks.index(TASK), tasks.index("install_managed") + 1)

    def test_no_customer_install_plan_runs_it(self):
        for plan_name, plan in self.config.get("plans", {}).items():
            with self.subTest(plan=plan_name):
                tasks = [s.get("task") or s.get("flow") for s in plan["steps"].values()]
                self.assertNotIn(TASK, tasks)
                for step in plan["steps"].values():
                    self.assertNotEqual(step.get("options", {}).get("path"), FOLDER)

    def test_allocation_is_not_in_the_post_install_folder(self):
        for dirpath, _, files in os.walk(os.path.join(ROOT, "unpackaged/post")):
            with self.subTest(folder=dirpath):
                self.assertFalse(any("cachePartition" in f for f in files))


if __name__ == "__main__":
    unittest.main()
