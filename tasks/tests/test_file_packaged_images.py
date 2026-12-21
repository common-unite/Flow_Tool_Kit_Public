"""Unit tests for FilePackagedImages (#875: file the packaged images into Flow Tool Kit folders).

Run with the CumulusCI interpreter from the repo root:
    "$HOME/Library/Application Support/pipx/venvs/cumulusci/bin/python" -m unittest discover -s tasks/tests -t .
"""

import logging
import re
import unittest
from pathlib import Path

import yaml

from cumulusci.core.exceptions import CumulusCIException

from tasks.file_packaged_images import FOLDER_BY_IMAGE, FilePackagedImages

REPO_ROOT = Path(__file__).resolve().parents[2]

# Importing the task loads cumulusci.core.config, which empties tasks.__path__; put this repo's folder
# back so the test modules after this one can import their tasks (same as test_publish_public_copy).
import tasks  # noqa: E402

if str(REPO_ROOT / "tasks") not in tasks.__path__:
    tasks.__path__.append(str(REPO_ROOT / "tasks"))

LIBRARY_ID, ROOT_ID = "058LIB", "07HROOT"


class FakeOrg:
    """The Asset Library's rows, answering the task's queries, inserts, action and updates."""

    def __init__(self, images=(), folders_on=False, can_enable=True):
        self.assets = [{"DeveloperName": name, "NamespacePrefix": namespace, "ContentDocumentId": f"069{name}"} for namespace, name in images]
        self.root_id = ROOT_ID if folders_on else None
        self.status = "C" if folders_on else None
        self.can_enable = can_enable
        self.folders = {}
        self.members = {}
        self.writes = 0
        if folders_on: self.place_all_at_root()
        self.ContentFolder = self

    def place_all_at_root(self):
        self.members = {f"07I{asset['ContentDocumentId']}": ROOT_ID for asset in self.assets}

    def add_folder(self, name, parent_id):
        folder_id = f"07H{len(self.folders)}"
        self.folders[folder_id] = {"Id": folder_id, "Name": name, "ParentContentFolderId": parent_id}
        return folder_id

    def query_all(self, soql):
        value = re.search(r"= '([^']*)'", soql).group(1)
        if "FROM ContentAsset" in soql: records = [asset for asset in self.assets if asset["NamespacePrefix"] == value]
        elif "FROM ContentWorkspace" in soql: records = [{"Id": LIBRARY_ID, "RootContentFolderId": self.root_id}]
        elif "FROM ContentFolderLink" in soql: records = [{"EnableFolderStatus": self.status}] if self.status else []
        elif "FROM ContentFolderMember" in soql: records = [{"Id": key, "ChildRecordId": key[3:]} for key, parent in self.members.items() if parent == value]
        else: records = [folder for folder in self.folders.values() if folder["ParentContentFolderId"] == value]
        return {"records": records}

    def create(self, record):
        self.writes += 1
        return {"id": self.add_folder(record["Name"], record["ParentContentFolderId"])}

    def restful(self, path, method, json):
        self.writes += 1
        if path.startswith("actions/"):
            if not self.can_enable: return [{"isSuccess": False, "errors": [{"message": "no access"}], "outputValues": None}]
            self.root_id, self.status = ROOT_ID, "C"
            self.place_all_at_root()
            return [{"isSuccess": True, "errors": None, "outputValues": {"rootFolderId": ROOT_ID}}]
        for record in json["records"]: self.members[record["id"]] = record["ParentContentFolderId"]
        return [{"success": True, "errors": []} for _ in json["records"]]

    def path_of(self, image):
        names, folder_id = [], self.members[f"07I069{image}"]
        while folder_id in self.folders:
            names.insert(0, self.folders[folder_id]["Name"])
            folder_id = self.folders[folder_id]["ParentContentFolderId"]
        return "/".join(names)


def run_task(org, dry_run=False):
    """The task against a fake org, skipping CumulusCI's org and option setup."""
    task = object.__new__(FilePackagedImages)
    task.logger = logging.getLogger("file_packaged_images_test")
    task.sf, task.namespace, task.dry_run, task.timeout = org, "FlowToolKit", dry_run, 0
    task._run_task()
    return task.return_values


PACKAGED = [("FlowToolKit", name) for name in FOLDER_BY_IMAGE]


class FilePackagedImagesTest(unittest.TestCase):
    def test_turns_folders_on_and_files_every_packaged_image(self):
        org = FakeOrg(PACKAGED)
        result = run_task(org)
        self.assertEqual(result["filed"], len(PACKAGED))
        self.assertEqual({name: org.path_of(name) for _, name in PACKAGED}, FOLDER_BY_IMAGE)
        self.assertEqual(org.path_of("Background_Volunteer_Team_Tables"), "Flow Tool Kit/Backgrounds/Volunteers/Teams")
        self.assertEqual(sum(folder["Name"] == "Backgrounds" for folder in org.folders.values()), 1)

    def test_second_run_changes_nothing(self):
        org = FakeOrg(PACKAGED)
        run_task(org)
        writes = org.writes
        self.assertEqual(run_task(org), {"filed": 0, "folders_created": 0})
        self.assertEqual(org.writes, writes)

    def test_image_an_admin_filed_stays(self):
        org = FakeOrg(PACKAGED, folders_on=True)
        org.members["07I069Cold_Bear_1"] = org.add_folder("Our Pictures", ROOT_ID)
        run_task(org)
        self.assertEqual(org.path_of("Cold_Bear_1"), "Our Pictures")
        self.assertEqual(org.path_of("Cold_Bear_2"), "Flow Tool Kit/Bears/Cold")

    def test_image_the_package_did_not_ship_stays(self):
        org = FakeOrg([(None, "Icon_Form"), ("FlowToolKit", "Not_In_The_List"), ("FlowToolKit", "Icon_User")])
        run_task(org)
        self.assertEqual(org.path_of("Icon_Form"), "")
        self.assertEqual(org.path_of("Not_In_The_List"), "")
        self.assertEqual(org.path_of("Icon_User"), "Flow Tool Kit/Icons")

    def test_upgrade_files_only_the_new_images_into_the_existing_folders(self):
        org = FakeOrg([image for image in PACKAGED if not image[1].startswith("Icon_")])
        run_task(org)
        org.assets.append({"DeveloperName": "Icon_Rocket", "NamespacePrefix": "FlowToolKit", "ContentDocumentId": "069Icon_Rocket"})
        org.members["07I069Icon_Rocket"] = ROOT_ID
        self.assertEqual(run_task(org), {"filed": 1, "folders_created": 1})
        self.assertEqual(org.path_of("Icon_Rocket"), "Flow Tool Kit/Icons")
        self.assertEqual(sum(folder["Name"] == "Flow Tool Kit" for folder in org.folders.values()), 1)

    def test_folders_that_cannot_be_turned_on_stop_with_the_steps_to_take(self):
        with self.assertRaisesRegex(CumulusCIException, "press New Folder once"): run_task(FakeOrg(PACKAGED, can_enable=False))

    def test_unfinished_or_failed_job_moves_nothing(self):
        for status, message in (("S", "still turning on"), ("F", "could not finish")):
            org = FakeOrg(PACKAGED, folders_on=True)
            org.status = status
            with self.subTest(status), self.assertRaisesRegex(CumulusCIException, message): run_task(org)
            self.assertEqual(org.writes, 0)

    def test_dry_run_writes_nothing(self):
        for folders_on in (False, True):
            org = FakeOrg(PACKAGED, folders_on=folders_on)
            run_task(org, dry_run=True)
            self.assertEqual(org.writes, 0)

    def test_every_image_in_the_package_has_a_folder(self):
        shipped = {path.name.removesuffix(".asset-meta.xml") for path in (REPO_ROOT / "force-app/main/default/contentassets").glob("*.asset-meta.xml")}
        self.assertEqual(shipped, set(FOLDER_BY_IMAGE))

    def test_every_plan_files_the_images_last_and_the_public_copies_ship_the_task(self):
        config = yaml.safe_load((REPO_ROOT / "cumulusci.yml").read_text())
        for name in ("install", "npc", "npsp", "upgrade"):
            steps = config["plans"][name]["steps"]
            last_step = steps[max(steps, key=lambda number: float(number))]
            self.assertEqual(last_step.get("task"), "file_packaged_images", name)
        self.assertEqual(config["tasks"]["file_packaged_images"]["class_path"], "tasks.file_packaged_images.FilePackagedImages")
        for name in ("github_copy_subtree", "publish_installers"): self.assertIn("tasks/", config["tasks"][name]["options"]["include"])


if __name__ == "__main__":
    unittest.main()
