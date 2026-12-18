"""Unit tests for PublishPublicCopy's checks: the public copy (Flow_Tool_Kit_Public)
must list only folders it ships and must deploy what it ships, never an empty package.

Run with the CumulusCI interpreter from the repo root:
    "$HOME/Library/Application Support/pipx/venvs/cumulusci/bin/python" -m unittest discover -s tasks/tests -t .

The two SfConvert tests run the real ``sf project convert source`` (skipped when sf
is not on PATH): they reproduce the empty NPC Conversion Mapping Defaults deploy.
"""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from cumulusci.core.exceptions import CumulusCIException

from tasks.publish_public_copy import (
    CommitDirWithDotFiles,
    default_check_paths,
    find_problems,
    trim_sfdx_project,
)

REPO_ROOT = Path(__file__).resolve().parents[2]

# Importing PublishSubtree loads cumulusci.core.config, which empties tasks.__path__
# (CumulusCI's synthetic package for repo tasks). Put this repo's folder back so the
# other test modules in this discover run can still import their tasks.
import tasks  # noqa: E402

if str(REPO_ROOT / "tasks") not in tasks.__path__:
    tasks.__path__.append(str(REPO_ROOT / "tasks"))

NPC_POST = "unpackaged/npc-conversion-post"

PROJECT = {
    "packageDirectories": [
        {"path": "force-app-kccg", "default": False},
        {"path": "force-app", "default": True},
        {"path": "force-app-npc", "default": False},
        {
            "path": "force-app-npc-conversion",
            "default": False,
            "package": "Flow Tool Kit: NPC | Form Template Extension",
            "unpackagedMetadata": {"path": "unpackaged/npc-build-test"},
        },
    ],
    "namespace": "FlowToolKit",
    "sourceApiVersion": "66.0",
}


def write(path, text="x"):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


class TrimSfdxProjectTest(unittest.TestCase):
    def setUp(self):
        self.copy = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.copy)
        write(self.copy / "sfdx-project.json", json.dumps(PROJECT))
        write(self.copy / "force-app/main/default/objects/A__c/A__c.object-meta.xml")
        write(self.copy / "force-app-npc-conversion/main/default/flows/F.flow-meta.xml")

    def test_drops_folders_the_copy_leaves_out(self):
        removed = trim_sfdx_project(self.copy)

        project = json.loads((self.copy / "sfdx-project.json").read_text())
        paths = [d["path"] for d in project["packageDirectories"]]
        self.assertEqual(paths, ["force-app", "force-app-npc-conversion"])
        self.assertEqual(
            removed, ["force-app-kccg", "force-app-npc", "unpackaged/npc-build-test"]
        )
        self.assertNotIn("unpackagedMetadata", project["packageDirectories"][1])
        self.assertEqual(project["namespace"], "FlowToolKit")

    def test_fails_when_no_default_folder_is_left(self):
        shutil.rmtree(self.copy / "force-app")

        with self.assertRaises(CumulusCIException):
            trim_sfdx_project(self.copy)


class FindProblemsTest(unittest.TestCase):
    def setUp(self):
        self.copy = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.copy)
        write(self.copy / ".forceignore", "package.xml\n")
        write(self.copy / NPC_POST / "customMetadata/X.md-meta.xml")

    def fake_convert(self, output):
        def convert(copy_dir, path, out_dir):
            write(Path(out_dir, "package.xml"))
            if output:
                write(Path(out_dir, "customMetadata/X.md"))

        return convert

    def test_passes_when_the_folder_converts_to_components(self):
        self.assertEqual(find_problems(self.copy, [NPC_POST], self.fake_convert(True)), [])

    def test_reports_an_empty_conversion(self):
        problems = find_problems(self.copy, [NPC_POST], self.fake_convert(False))

        self.assertEqual(len(problems), 1)
        self.assertIn("converts to an empty package", problems[0])

    def test_reports_a_missing_forceignore(self):
        (self.copy / ".forceignore").unlink()

        problems = find_problems(self.copy, [NPC_POST], self.fake_convert(True))

        self.assertEqual(len(problems), 1)
        self.assertIn(".forceignore is missing", problems[0])

    def test_reports_a_missing_folder(self):
        problems = find_problems(self.copy, ["unpackaged/absent"], self.fake_convert(True))

        self.assertEqual(problems, ["unpackaged/absent is missing or empty in the public copy."])

    def test_metadata_api_folder_is_not_converted(self):
        write(self.copy / "unpackaged/mdapi/package.xml")
        write(self.copy / "unpackaged/mdapi/flows/F.flow")

        def must_not_convert(*args):
            raise AssertionError("an MDAPI folder deploys as is")

        self.assertEqual(find_problems(self.copy, ["unpackaged/mdapi"], must_not_convert), [])

    def test_default_check_paths_are_the_included_deploy_folders(self):
        includes = ["cumulusci.yml", "orgs/", "tasks/", "force-app-post/", NPC_POST + "/",
                    "force-app/main/default/objects/", ".forceignore"]

        self.assertEqual(
            default_check_paths(includes),
            ["force-app-post", NPC_POST, "force-app/main/default/objects"],
        )


@unittest.skipUnless(shutil.which("sf"), "sf CLI not on PATH")
class SfConvertTest(unittest.TestCase):
    """The real conversion, in the layout a consuming project gives a CumulusCI source."""

    def setUp(self):
        self.consumer = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.consumer)
        write(self.consumer / ".forceignore", "# consuming project\n")
        self.copy = self.consumer / ".cci/projects/public_copy/checkout"
        shutil.copytree(REPO_ROOT / NPC_POST, self.copy / NPC_POST)
        write(self.copy / "sfdx-project.json", json.dumps(PROJECT))
        write(self.copy / "force-app/main/default/objects/A__c/A__c.object-meta.xml")

    def test_without_its_own_forceignore_the_deploy_folder_converts_empty(self):
        problems = find_problems(self.copy, [NPC_POST])

        self.assertEqual(len(problems), 2)
        self.assertIn(".forceignore is missing", problems[0])
        self.assertIn("converts to an empty package", problems[1])

    def test_with_the_repo_forceignore_and_trimmed_project_it_converts_the_records(self):
        shutil.copy(REPO_ROOT / ".forceignore", self.copy / ".forceignore")
        trim_sfdx_project(self.copy)

        self.assertEqual(find_problems(self.copy, [NPC_POST]), [])


if __name__ == "__main__":
    unittest.main()


class CommitDirWithDotFilesTest(unittest.TestCase):
    """CumulusCI's CommitDir skips dot files, so .forceignore never reached the public copy (#1505)."""

    def test_pushes_forceignore_that_commitdir_would_skip(self):
        local = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, local)
        (local / ".forceignore").write_text("**/jsconfig.json\n")
        (local / "README.md").write_text("copy\n")
        committer = CommitDirWithDotFiles.__new__(CommitDirWithDotFiles)
        committer.local_dir, committer.repo_dir, committer.tree, committer.dry_run = str(local), "", [], True
        committer._get_content_or_sha = lambda content, dry_run: {"content": content.decode()}
        new_tree_list = []
        committer._add_new_files_to_tree(new_tree_list)
        self.assertEqual(sorted(item["path"] for item in new_tree_list), [".forceignore", "README.md"])
