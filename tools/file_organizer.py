import shutil
from pathlib import Path
from core.base_tool import BaseTool


class FileOrganizer(BaseTool):
    """
    Scans a folder and sorts files into subfolders
    based on their extension. Settings come from config.yaml.
    """

    def __init__(self, config: dict):
        super().__init__(config)
        self.source_path = Path(
            self.config["file_organizer"]["path"]
        ).expanduser()
        self.extensions = self.config["file_organizer"]["extensions"]

    def run(self):
        self.log_info(f"Starting file organizer on: {self.source_path}")

        if not self.source_path.exists():
            self.log_error(f"Folder not found: {self.source_path}")
            return

        moved   = 0
        skipped = 0

        for file in self.source_path.iterdir():
            if file.is_dir():
                continue

            if file.name.lower() in {"desktop.ini", "thumbs.db"}:
                continue

            dest_folder = self._get_destination(file.suffix.lower())

            if dest_folder is None:
                self.log_warning(f"Unknown extension: {file.suffix} — skipped {file.name}")
                skipped += 1
                continue

            dest_path = self.source_path / dest_folder
            dest_path.mkdir(exist_ok=True)

            if (dest_path / file.name).exists():
                self.log_warning(f"Already exists, skipped: {file.name}")
                skipped += 1
                continue

            shutil.move(str(file), str(dest_path / file.name))
            self.log_info(f"Moved {file.name} -> {dest_folder}/")
            moved += 1

        self.log_info(f"Done. {moved} files moved, {skipped} skipped.")

    def run_on_file(self, file_path: str):
        """Organizes a single file. Called by FileWatcher."""
        file = Path(file_path)

        self.log_info(f"Detected: {file}")
        self.log_info(f"Exists: {file.exists()}")

        if not file.exists():
            return

        if file.name.lower() in {"desktop.ini", "thumbs.db"}:
            return

        dest_folder = self._get_destination(file.suffix.lower())

        if dest_folder is None:
            self.log_warning(f"Unknown extension: {file.suffix} — skipped {file.name}")
            return

        dest_path = self.source_path / dest_folder
        dest_path.mkdir(exist_ok=True)

        if (dest_path / file.name).exists():
            self.log_warning(f"Already exists, skipped: {file.name}")
            return

        shutil.move(str(file), str(dest_path / file.name))
        self.log_info(f"Auto-moved {file.name} -> {dest_folder}/")

    def _get_destination(self, extension: str):
        """Returns folder name for a given extension. None if unknown."""
        for folder, ext_list in self.extensions.items():
            if extension in ext_list:
                return folder
        return None


if __name__ == "__main__":
    from core.config_loader import load_config

    config = load_config()
    organizer = FileOrganizer(config)
    organizer.run()