"""Publish the public copy (Flow_Tool_Kit_Public) and prove it can deploy what it ships.

The public copy is a subset of this repo: CumulusCI's PublishSubtree copies only
the ``include`` paths. Other projects run Flow Tool Kit's install and setup steps
from it (hosted MetaDeploy cannot read this private repo), and CumulusCI keeps
such a source as a checkout under the consuming project's hidden ``.cci/`` folder.
Two things then broke the NPC extension's Conversion Mapping Defaults step so
that it deployed an empty package and still reported success:

* The copy had no ``.forceignore``. ``sf project convert source`` looks for one
  by walking up from the folder, so it found the CONSUMING project's file. Any
  ``.forceignore`` brings the built-in rule that ignores hidden folders, and every
  path in the checkout sits under ``.cci/``, so every file was ignored and only
  ``package.xml`` came out.
* ``sfdx-project.json`` listed package folders the copy leaves out
  (``force-app-kccg``, ``force-app-npc``).

This task publishes the copy the same way PublishSubtree does, with three steps
before the commit:

1. ``sfdx-project.json`` in the copy is rewritten to list only the folders the
   copy contains (a package's ``unpackagedMetadata`` folder too, when absent).
2. The copy must contain ``.forceignore`` (it is in the include list).
3. Each folder a setup step deploys is converted the way a consuming project
   would convert it, inside a ``.cci/`` folder under a project that has its own
   ``.forceignore``. A folder that comes out empty fails the publish, before
   anything is pushed.

With ``dry_run: True`` it builds and checks the copy and pushes nothing, so the
check can run on any branch:
``cci task run publish_installers -o ref heads/<branch> -o dry_run True``.

Register in ``cumulusci.yml`` with ``class_path: tasks.publish_public_copy.PublishPublicCopy``.
"""

import json
import subprocess
import tempfile
from pathlib import Path

from cumulusci.core.exceptions import CumulusCIException
from cumulusci.core.utils import process_list_arg
from cumulusci.tasks.github.publish import PublishSubtree
from cumulusci.tasks.github.util import CommitDir

SFDX_PROJECT = "sfdx-project.json"
FORCEIGNORE = ".forceignore"
# CumulusCI's CommitDir never pushes a file whose name starts with a dot, so the copy's
# .forceignore passed the local check and never reached GitHub (#1505, found at the 5.10 beta).
DOT_FILES_TO_PUSH = (FORCEIGNORE,)


class CommitDirWithDotFiles(CommitDir):
    """CommitDir that also pushes the named dot files at the copy's root."""

    def _add_new_files_to_tree(self, new_tree_list):
        super()._add_new_files_to_tree(new_tree_list)
        in_tree = {self._get_item_sub_path(item) for item in self.tree if item["path"].startswith(self.repo_dir)}
        for name in DOT_FILES_TO_PUSH:
            local_file = Path(self.local_dir, name)
            if not local_file.is_file() or name in in_tree:
                continue
            new_item = {"path": f"{self.repo_dir}/{name}" if self.repo_dir else name, "mode": "100644", "type": "blob"}
            new_item.update(self._get_content_or_sha(local_file.read_bytes(), self.dry_run))
            new_tree_list.append(new_item)
# Included folders whose names start with these are metadata a setup step deploys.
DEPLOY_PREFIXES = ("force-app", "unpackaged/")


def trim_sfdx_project(copy_dir):
    """Rewrite the copy's sfdx-project.json to list only folders the copy contains.

    Returns the paths it removed. Raises when no default package folder is left,
    because sf needs one to resolve the project.
    """
    project_file = Path(copy_dir, SFDX_PROJECT)
    if not project_file.exists():
        raise CumulusCIException(f"The public copy has no {SFDX_PROJECT}.")
    project = json.loads(project_file.read_text())
    kept, removed = [], []
    for package_dir in project.get("packageDirectories", []):
        if not Path(copy_dir, package_dir["path"]).is_dir():
            removed.append(package_dir["path"])
            continue
        unpackaged = package_dir.get("unpackagedMetadata", {}).get("path")
        if unpackaged and not Path(copy_dir, unpackaged).is_dir():
            removed.append(unpackaged)
            package_dir = {k: v for k, v in package_dir.items() if k != "unpackagedMetadata"}
        kept.append(package_dir)
    if not any(package_dir.get("default") for package_dir in kept):
        raise CumulusCIException(
            f"The public copy would have no default package folder in {SFDX_PROJECT}; "
            "add the default folder (or part of it) to the include list."
        )
    project["packageDirectories"] = kept
    project_file.write_text(json.dumps(project, indent=2) + "\n")
    return removed


def default_check_paths(includes):
    """The included folders a setup step deploys: force-app* and unpackaged/*."""
    return [
        name.rstrip("/")
        for name in includes
        if name.endswith("/") and name.startswith(DEPLOY_PREFIXES)
    ]


def sf_convert(copy_dir, path, out_dir):
    """Convert one source folder to metadata API format, run from the copy's root."""
    result = subprocess.run(
        ["sf", "project", "convert", "source", "-r", path, "-d", str(out_dir), "--json"],
        cwd=copy_dir,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise CumulusCIException(
            f"sf project convert source failed for {path}: {result.stdout or result.stderr}"
        )


def find_problems(copy_dir, check_paths, convert=sf_convert):
    """Return one line per reason the copy cannot deploy what it ships; empty when it can.

    ``copy_dir`` must sit inside a hidden folder under a project with its own
    .forceignore (see PublishPublicCopy._run_task), the layout a consuming project
    gives a CumulusCI source.
    """
    problems = []
    if not Path(copy_dir, FORCEIGNORE).is_file():
        problems.append(
            f"{FORCEIGNORE} is missing: sf would use the consuming project's file, which "
            "ignores everything under its hidden .cci folder. Add it to the include list."
        )
    with tempfile.TemporaryDirectory() as scratch:
        for index, path in enumerate(check_paths):
            folder = Path(copy_dir, path)
            files = [f for f in folder.rglob("*") if f.is_file()] if folder.is_dir() else []
            if not files:
                problems.append(f"{path} is missing or empty in the public copy.")
                continue
            if Path(folder, "package.xml").exists():
                # Metadata API format: deployed as is, no conversion.
                if len(files) == 1:
                    problems.append(f"{path} holds only package.xml.")
                continue
            out_dir = Path(scratch, str(index))
            convert(copy_dir, path, out_dir)
            converted = [
                f for f in out_dir.rglob("*") if f.is_file() and f.name != "package.xml"
            ] if out_dir.is_dir() else []
            if not converted:
                problems.append(
                    f"{path} converts to an empty package from the public copy, so its "
                    "deploy would report success and change nothing."
                )
    return problems


class PublishPublicCopy(PublishSubtree):
    task_docs = (
        "Publish the public copy like github_copy_subtree, after trimming its "
        "sfdx-project.json to the folders it ships and proving each deployed folder "
        "converts to a non-empty package from a consuming project's .cci folder."
    )

    task_options = {
        **PublishSubtree.task_options,
        "check_paths": {
            "description": "Folders that must convert to a non-empty package from the "
            "public copy. Defaults to every included folder starting with force-app "
            "or unpackaged/."
        },
    }

    def _init_options(self, kwargs):
        super()._init_options(kwargs)
        check_paths = self.options.get("check_paths")
        self.options["check_paths"] = (
            [p.rstrip("/") for p in process_list_arg(check_paths)]
            if check_paths
            else default_check_paths(self.options["include"])
        )

    def _run_task(self):
        self.target_repo = self._get_target_repo_api()
        self._set_ref()

        with tempfile.TemporaryDirectory() as consumer:
            # The layout a consuming project gives a CumulusCI source: a checkout under
            # its hidden .cci folder, below a project that has its own .forceignore.
            Path(consumer, FORCEIGNORE).write_text("# consuming project\n")
            target = Path(consumer, ".cci", "projects", "public_copy", "checkout")
            target.mkdir(parents=True)

            self._download_repo_and_extract(str(target))
            self._rename_files(str(target))
            self._prepare_copy(target)

            commit = self._create_commit(str(target))
            if commit and self.options["create_release"]:
                self._create_release(str(target), commit.sha)

    def _create_commit(self, path):
        committer = CommitDirWithDotFiles(self.target_repo, logger=self.logger)
        message = f"Published content from ref {self.ref}"
        if "tag_name" in self.options:
            message += f"\n\nTag {self.tag_name}"
        return committer(path, self.options["branch"], repo_dir="", commit_message=message, dry_run=self.options["dry_run"])

    def _prepare_copy(self, target):
        removed = trim_sfdx_project(target)
        if removed:
            self.logger.info(
                f"{SFDX_PROJECT} in the public copy no longer lists: {', '.join(removed)}"
            )
        problems = find_problems(target, self.options["check_paths"])
        if problems:
            raise CumulusCIException(
                "The public copy cannot deploy what it ships, so nothing was published:\n- "
                + "\n- ".join(problems)
            )
        self.logger.info(
            f"Public copy checked: {len(self.options['check_paths'])} deploy folders "
            "convert to non-empty packages."
        )
