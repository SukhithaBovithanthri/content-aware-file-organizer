import json
import os
from PyPDF2 import PdfReader

def normalize(text):
    return "".join(text.upper().split())


# Load JSON configs

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# COURSE DETECTION — FILENAME

def detect_course_from_filename(filename, courses_config):
    normalized_filename = normalize(filename)

    for course in courses_config.values():
        for alias in course["aliases"]:
            if normalize(alias) in normalized_filename:
                return course["folder_name"]

    return None


# COURSE DETECTION — CONTENT (PDF)

def detect_course_from_content(file_path, courses_config):
    if not file_path.lower().endswith(".pdf"):
        return None

    try:
        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages[:3]:
            text += page.extract_text() or ""

        normalized_text = normalize(text)

        for course in courses_config.values():
            for alias in course["aliases"]:
                if normalize(alias) in normalized_text:
                    return course["folder_name"]

    except Exception:
        return None

    return None


# SUBFOLDER — FILENAME

def detect_subfolder_from_filename(filename, subfolder_rules):
    name = filename.lower()

    for subfolder, keywords in subfolder_rules.items():
        for keyword in keywords:
            if keyword in name:
                return subfolder

    return None


# SUBFOLDER — CONTENT (PDF)

def detect_subfolder_from_content(file_path, subfolder_rules):
    if not file_path.lower().endswith(".pdf"):
        return None

    try:
        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages[:3]:
            text += page.extract_text() or ""

        text = text.lower()

        for subfolder, keywords in subfolder_rules.items():
            for keyword in keywords:
                if keyword in text:
                    return subfolder

    except Exception:
        return None

    return None
