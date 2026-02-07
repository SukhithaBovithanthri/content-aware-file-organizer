import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from main import process_single_file
from logger import logger


class InboxHandler(FileSystemEventHandler):
    """
    Handles new files added to the inbox directory.
    """

    def on_created(self, event):
        # Ignore folders
        if event.is_directory:
            return

        file_path = event.src_path
        filename = os.path.basename(file_path)

        logger.info(f"New file detected: {filename}")

        # Small delay to ensure file is fully written
        time.sleep(1)

        try:
            process_single_file(file_path)
        except Exception as e:
            logger.error(f"Error processing {filename}: {e}")


def start_watching(inbox_dir):
    """
    Starts watchdog observer on inbox directory.
    """

    event_handler = InboxHandler()
    observer = Observer()
    observer.schedule(event_handler, inbox_dir, recursive=False)

    observer.start()
    logger.info("Watching inbox folder...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        logger.info("Stopping watcher...")

    observer.join()
