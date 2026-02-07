import os
import shutil


def safe_move(src_path, dest_dir):
    """
    Moves a file safely to the destination directory.

    - Prevents overwriting existing files
    - Auto-renames duplicates (file_1, file_2, ...)
    - Silently skips missing or locked files
    """

    # If the file no longer exists, skip
    if not os.path.exists(src_path):
        return

    # Ensure destination directory exists
    os.makedirs(dest_dir, exist_ok=True)

    # Split filename and extension
    filename = os.path.basename(src_path)
    name, ext = os.path.splitext(filename)

    # Initial destination path
    dest_path = os.path.join(dest_dir, filename)

    try:
        # If no file conflict, move directly
        if not os.path.exists(dest_path):
            shutil.move(src_path, dest_path)
            return

        # Resolve name conflict by auto-renaming
        counter = 1
        while True:
            new_filename = f"{name}_{counter}{ext}"
            new_dest_path = os.path.join(dest_dir, new_filename)

            if not os.path.exists(new_dest_path):
                shutil.move(src_path, new_dest_path)
                break

            counter += 1

    except PermissionError:
        # File is open or locked → skip safely
        return
    except Exception:
        # Any unexpected error → skip safely
        return
