import os
import time

from rules import (
    detect_course_from_filename,
    detect_course_from_content,
    detect_subfolder_from_filename,
    detect_subfolder_from_content
)

from file_manager import safe_move
from logger import logger
from config_loader import load_config

INBOX_DIR = "inbox"
GENERAL_DIR = "General"
COURSES_ROOT = "Courses"


# Load config once at startup 
COURSE_MAP, SUBFOLDER_RULES = load_config()

def process_single_file(src_path):
    """
    Processes a SINGLE file using rule priority:
    filename → content
    """

    if not os.path.isfile(src_path):
        return

    filename = os.path.basename(src_path)

    logger.info(f"Processing file: {filename}")

    # Small delay to avoid partial downloads
    time.sleep(0.5)

   
    # COURSE DETECTION (FILENAME → CONTENT)
    
    course_name = detect_course_from_filename(filename, COURSE_MAP)
    if course_name:
       course_dir = os.path.join(COURSES_ROOT, course_name)


    if not course_dir:
        course_dir = detect_course_from_content(src_path, COURSE_MAP)

    if not course_dir:
        logger.warning(
            f"No course detected for '{filename}' → Sent to General"
        )
        os.makedirs(GENERAL_DIR, exist_ok=True)
        safe_move(src_path, GENERAL_DIR)
        return

    logger.info(f"Course detected: {course_dir}")
    os.makedirs(course_dir, exist_ok=True)

    
    # SUBFOLDER DETECTION (FILENAME → CONTENT)
   
    subfolder = detect_subfolder_from_filename(filename, SUBFOLDER_RULES)

    if not subfolder:
        subfolder = detect_subfolder_from_content(src_path, SUBFOLDER_RULES)

    if subfolder:
        destination_dir = os.path.join(course_dir, subfolder)
        os.makedirs(destination_dir, exist_ok=True)
        logger.info(f"Subfolder detected: {subfolder}")
    else:
        destination_dir = course_dir
        logger.info(
            "No subfolder match → File kept in course root"
        )

    
    # MOVE FILE SAFELY (NO OVERWRITE)
    
    safe_move(src_path, destination_dir)
    logger.info(f"Moved '{filename}' → {destination_dir}")


def process_existing_files():
    """
    Processes files already present in inbox at startup.
    Prevents re-processing by watchdog.
    """

    if not os.path.exists(INBOX_DIR):
        os.makedirs(INBOX_DIR, exist_ok=True)
        return

    for filename in os.listdir(INBOX_DIR):
        path = os.path.join(INBOX_DIR, filename)
        process_single_file(path)


# ENTRY POINT

if __name__ == "__main__":
    from watcher import start_watching

    logger.info("File Organizer started")

    # One-time cleanup
    process_existing_files()

    # Continuous monitoring
    start_watching(INBOX_DIR)
