import os


def build_course_map(courses_path):
    """
    Scans the given courses directory and builds a dictionary
    mapping course codes to their full folder paths.

    """

    course_map = {}

    # List all items in the Courses directory
    items = os.listdir(courses_path)

    for item in items:
        full_path = os.path.join(courses_path, item)

        # Ensure only directories are processed
        if os.path.isdir(full_path):
            parts = item.split(" ")

            # Basic validation: expecting at least 2 parts (e.g., SCS 1308)
            if len(parts) >= 2:
                course_code = parts[0] + " " + parts[1]
                course_map[course_code] = full_path

    return course_map
