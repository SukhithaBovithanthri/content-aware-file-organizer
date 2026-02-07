import json

def load_config(config_path="config.json"):
    """
    Loads configuration from JSON file.
    Returns course map and subfolder rules.
    """

    with open(config_path, "r") as file:
        config = json.load(file)

    courses = config.get("courses", {})
    subfolders = config.get("subfolders", {})

    return courses, subfolders
