import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from core.base_tool import BaseTool
from tools.file_organizer import FileOrganizer


class FileEventHandler(FileSystemEventHandler):
    """
    Watches for new files and triggers FileOrganizer automatically.
    """

    def __init__(self, organizer: FileOrganizer):
        self.organizer = organizer

    def on_created(self, event):
        """Fires when a new file appears."""
        if event.is_directory:
            return
        time.sleep(2)
        self.organizer.run_on_file(event.src_path)

    def on_moved(self, event):
        """Fires when .tmp renames to real file after download finishes."""
        if event.is_directory:
            return
        time.sleep(1)
        self.organizer.run_on_file(event.dest_path)


class FileWatcher(BaseTool):
    """
    Monitors a folder continuously in background.
    Triggers FileOrganizer when any new file appears.
    """

    def __init__(self, config: dict):
        super().__init__(config)
        self.watch_path = self.config["file_watcher"]["path"]
        self.organizer  = FileOrganizer(config)

    def run(self):
        self.log_info(f"Watching: {self.watch_path}")
        self.log_info("Press Ctrl+C to stop...")

        handler  = FileEventHandler(self.organizer)
        observer = Observer()
        observer.schedule(handler, path=self.watch_path, recursive=False)
        observer.start()

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()
            self.log_info("Watcher stopped.")

        observer.join()


if __name__ == "__main__":
    from core.config_loader import load_config

    config = load_config()
    watcher = FileWatcher(config)
    watcher.run()