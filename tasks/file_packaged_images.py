"""CCI task that files the package's public images into folders in the org's Asset Library (#875).

A package cannot carry a file's folder: ContentAsset metadata has none, so every packaged image
lands in the subscriber's Asset Library as one flat list. This task files them under one outer
folder, Flow Tool Kit, so the Select Image window and Files show them in groups.

What it does, through the REST API as the installing admin:
    1. finds the Asset Library and, when it has no folders yet, turns them on with the standard
       action contentWorkspaceEnableFolders, which places every file at the library's root;
    2. finds the packaged images (by namespace and name, IMAGE_FOLDERS) still at that root;
    3. creates only the folders those images need, and moves them in.

What it never does: move an image that is already in any folder, touch a file the package did not
ship, or delete or rename a folder. Re-running is a no-op. A packaged image with no line in
IMAGE_FOLDERS stays at the root; tasks/tests/test_file_packaged_images.py fails when a new image
has none.

Lives in this repo's ``tasks/`` package so MetaDeploy can import it: the public copy ships
``tasks/`` and the worker runs stock CumulusCI.

Register in ``cumulusci.yml``::

    tasks:
        file_packaged_images:
            class_path: tasks.file_packaged_images.FilePackagedImages

Usage::

    cci task run file_packaged_images --org <subscriber>
    cci task run file_packaged_images --org <org> -o dry_run True     # report only
"""

import time

from simple_salesforce.exceptions import SalesforceError

from cumulusci.core.exceptions import CumulusCIException
from cumulusci.core.utils import process_bool_arg
from cumulusci.tasks.salesforce import BaseSalesforceApiTask

# The same in every org; the library's Name is translated.
ASSET_LIBRARY = "sfdc_asset_company_assets"
OUTER_FOLDER = "Flow Tool Kit"
IMAGE_FOLDERS = {
    "Backgrounds": ["Background_Farmland_Aerial"],
    "Backgrounds/Energy": [
        "Background_Solar_Panel_Install",
        "Background_Turbine_Blades_Blue",
        "Background_Wind_Farm_Mountains",
        "Background_Wind_Turbine_Sky",
    ],
    "Backgrounds/Nature": [
        "Background_Bamboo_Forest_Joy",
        "Background_Forest_Sunbeams",
        "Background_Green_Leaves_Banner",
        "Background_Mountain_Meadow_Sunset",
    ],
    "Backgrounds/Volunteers": [
        "Background_Shoreline_Cleanup_Sunset",
        "Background_Tree_Planting_Autumn",
        "Background_Volunteer_Build_Day",
    ],
    "Backgrounds/Volunteers/Teams": ["Background_Volunteer_Team_Tables", "Background_Volunteer_Team_Talking"],
    "Bears/Cold": ["Cold_Bear_1", "Cold_Bear_2"],
    "Bears/Delightful": ["Delightful_Bear_3", "Delightful_Bear_4"],
    "Bears/Hot": ["Hot_Bear_1", "Hot_Bear_2"],
    "Bears/Just Right": ["Just_Right_Bear_1", "Just_Right_Bear_2"],
    "Icons": [
        "Icon_Form",
        "Icon_Gear_Database",
        "Icon_Gear_Settings",
        "Icon_Mobile",
        "Icon_Puzzle",
        "Icon_Rocket",
        "Icon_Search",
        "Icon_User",
        "Icon_Waitlist",
        "Icon_Website",
    ],
    "Logos": ["CommonUnite_Leaf", "FlowToolKit_Gray", "FlowToolKit_White", "cUniteLogo_128x12801"],
    "People": ["People_Volunteer_Pair", "People_Volunteer_Seniors"],
}
FOLDER_BY_IMAGE = {image: f"{OUTER_FOLDER}/{folder}" for folder, images in IMAGE_FOLDERS.items() for image in images}

BY_HAND = (
    "The images are installed and work without folders. To get them, open Files > Libraries > Asset Library, "
    "press New Folder once, then run this installer again."
)
UPDATE_BATCH = 200


class FilePackagedImages(BaseSalesforceApiTask):
    task_docs = "File the package's public images into folders under Flow Tool Kit in the org's Asset Library (#875)."

    task_options = {
        "namespace": {"description": "Namespace of the packaged images. Default: the project's package namespace"},
        "dry_run": {"description": "Report what would be filed without changing the org. Default: False"},
        "timeout": {"description": "Seconds to wait for Salesforce to finish turning folders on. Default: 300"},
    }

    def _init_options(self, kwargs):
        super()._init_options(kwargs)
        self.namespace = self.options.get("namespace") or self.project_config.project__package__namespace
        self.dry_run = process_bool_arg(self.options.get("dry_run") or False)
        self.timeout = int(self.options.get("timeout") or 300)

    def _run_task(self):
        self.return_values = {"filed": 0, "folders_created": 0}
        images = self._packaged_images()
        library = self._query(f"SELECT Id, RootContentFolderId FROM ContentWorkspace WHERE DeveloperName = '{ASSET_LIBRARY}'")
        if not images or not library:
            self.logger.info("No packaged images in this org's Asset Library. Nothing to file.")
            return

        root_id = library[0]["RootContentFolderId"]
        if not root_id and self.dry_run:
            self.logger.info(f"Dry run: folders are off in the Asset Library; would turn them on and file {len(images)} image(s).")
            return
        if not root_id: root_id = self._enable_folders(library[0]["Id"])
        self._wait_for_folders(library[0]["Id"])

        at_root = self._query(f"SELECT Id, ChildRecordId FROM ContentFolderMember WHERE ParentContentFolderId = '{root_id}'")
        to_file = {record["Id"]: images[record["ChildRecordId"]] for record in at_root if record["ChildRecordId"] in images}
        if not to_file:
            self.logger.info("Every packaged image is already in a folder. Nothing to file.")
            return
        if self.dry_run:
            for image in sorted(to_file.values()): self.logger.info(f"  would file {image} in {FOLDER_BY_IMAGE[image]}")
            return
        self._file_images(to_file, root_id)

    def _query(self, soql):
        return self.sf.query_all(soql)["records"]

    def _packaged_images(self):
        """{ContentDocument Id: image name} for the images the package shipped that have a folder."""
        records = self._query(f"SELECT DeveloperName, ContentDocumentId FROM ContentAsset WHERE NamespacePrefix = '{self.namespace}'")
        return {record["ContentDocumentId"]: record["DeveloperName"] for record in records if record["DeveloperName"] in FOLDER_BY_IMAGE}

    def _enable_folders(self, library_id):
        try:
            result = self.sf.restful("actions/standard/contentWorkspaceEnableFolders", method="POST", json={"inputs": [{"Id": library_id}]})[0]
        except SalesforceError as error:
            raise CumulusCIException(f"Salesforce did not turn on folders in the Asset Library: {error}. {BY_HAND}") from error
        root_id = (result.get("outputValues") or {}).get("rootFolderId")
        if not result.get("isSuccess") or not root_id:
            raise CumulusCIException(f"Salesforce did not turn on folders in the Asset Library: {result.get('errors')}. {BY_HAND}")
        self.logger.info("Turned on folders in the Asset Library.")
        return root_id

    def _wait_for_folders(self, library_id):
        """Salesforce tracks turning folders on as a job: Started, Completed or Failed."""
        deadline = time.monotonic() + self.timeout
        while True:
            link = self._query(f"SELECT EnableFolderStatus FROM ContentFolderLink WHERE ParentEntityId = '{library_id}'")
            status = link[0]["EnableFolderStatus"] if link else None
            if status == "C": return
            if status == "F": raise CumulusCIException(f"Salesforce could not finish turning on folders in the Asset Library. {BY_HAND}")
            if time.monotonic() >= deadline:
                raise CumulusCIException("Salesforce is still turning on folders in the Asset Library. Run this installer again later to file the images.")
            time.sleep(5)

    def _file_images(self, to_file, root_id):
        folder_ids = {"": root_id}
        for path in sorted({FOLDER_BY_IMAGE[image] for image in to_file.values()}): self._ensure_folder(path, folder_ids)

        updates = [
            {"attributes": {"type": "ContentFolderMember"}, "id": member_id, "ParentContentFolderId": folder_ids[FOLDER_BY_IMAGE[image]]}
            for member_id, image in to_file.items()
        ]
        failures = []
        for start in range(0, len(updates), UPDATE_BATCH):
            batch = updates[start : start + UPDATE_BATCH]
            results = self.sf.restful("composite/sobjects", method="PATCH", json={"allOrNone": False, "records": batch})
            for update, result in zip(batch, results):
                image = to_file[update["id"]]
                if result["success"]:
                    self.return_values["filed"] += 1
                    self.logger.info(f"  {image} filed in {FOLDER_BY_IMAGE[image]}")
                else: failures.append(f"{image}: {'; '.join(error['message'] for error in result['errors'])}")
        self.logger.info(f"{self.return_values['filed']} image(s) filed, {self.return_values['folders_created']} folder(s) created.")
        if failures:
            raise CumulusCIException("Some packaged images could not be filed; run this installer again to retry them:\n- " + "\n- ".join(failures))

    def _ensure_folder(self, path, folder_ids):
        """Fill folder_ids with the Id of every folder on the path, creating the ones the library lacks."""
        parent_path = ""
        for name in path.split("/"):
            current_path = f"{parent_path}/{name}".strip("/")
            if current_path not in folder_ids:
                parent_id = folder_ids[parent_path]
                existing = self._query(f"SELECT Id, Name FROM ContentFolder WHERE ParentContentFolderId = '{parent_id}'")
                match = next((folder["Id"] for folder in existing if folder["Name"].lower() == name.lower()), None)
                if not match:
                    match = self.sf.ContentFolder.create({"Name": name, "ParentContentFolderId": parent_id})["id"]
                    self.return_values["folders_created"] += 1
                folder_ids[current_path] = match
            parent_path = current_path
