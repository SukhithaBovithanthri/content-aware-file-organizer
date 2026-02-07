# Content-Aware Download Automation System

A Python-based automation system that intelligently organizes downloaded files by analyzing filenames and document content.  
Designed to improve productivity for students by eliminating manual file sorting.

---

## Demo

[![Demo Video](https://img.youtube.com/vi/FH5rmtk9BsY/0.jpg)](https://youtu.be/FH5rmtk9BsY)

This demo shows:
- Real-time detection of newly downloaded files
- Course identification using filename and PDF content analysis
- Subfolder classification into Slides and Assignments
- Safe automated file movement with logging

---

## Problem Statement

University students frequently download lecture slides, assignments, tutorials, and notices from LMS platforms, email, and shared links.  
Manually organizing these files is repetitive, time-consuming, and error-prone — especially during busy academic periods.

Most browsers lack built-in intelligence to route downloads based on *what the file actually is*.

---

## Objectives

- Automatically detect newly downloaded files
- Classify files using filename and document content
- Organize files into course-specific folders
- Further classify files into meaningful subfolders
- Operate continuously with minimal user interaction

---

## System Overview

The system runs as a background utility that monitors a designated INBOX directory.  
When a new file appears, it:

1. Detects the file creation event
2. Extracts metadata (filename, extension)
3. Applies rule-based classification:
   - Filename-based detection (fast)
   - Content-based detection for PDFs (fallback)
4. Determines the destination course folder
5. Classifies into subfolders if applicable
6. Safely moves the file and logs the action

---

project-root/
│
├── inbox/ # Monitored download folder
├── Courses/ # Auto-organized course folders
│ ├── CS101/
│ │ ├── Slides/
│ │ └── Assignments/
│ └── CS202/
│
├── General/ # Fallback for unclassified files
├── rules.py # Classification logic
├── watcher.py # File system monitoring (watchdog)
├── main.py # Entry point
├── config.json # Course & subfolder rules
├── logger.py # Logging configuration
├── file_manager.py # Safe file movement logic
└── file_organizer.log # Execution logs



---

## Classification Logic

### Course Detection (Priority Order)
1. Filename-based detection
2. PDF content-based detection
3. Default to General folder

### Subfolder Detection (Inside Course Folder)
- Slides → keywords like `slide`, `lecture`, `week`
- Assignments → keywords like `assignment`, `lab`, `tutorial`
- If no match → file remains in course root directory

No unnecessary “Other” subfolders are created.

---

## Logging Strategy

### Logged Events
- File detection
- Course detection
- Subfolder classification
- Successful moves
- Warnings for unmatched files
- Errors during file operations

This improves traceability, debugging, and reliability.

---

## Technologies Used

### Language
- **Python 3**

### Libraries
- `watchdog` – real-time file system monitoring
- `PyPDF2` – PDF content extraction
- `os`, `shutil`, `logging` – file handling and system operations

### Tools
- Visual Studio Code
- Git & GitHub
- OBS Studio (demo recording)
- CapCut (video editing)

---

## Edge Case Handling

- Duplicate filenames → safely renamed (no overwrite)
- Corrupted or unreadable PDFs → ignored gracefully
- Unsupported file types → sent to General
- Multiple course codes detected → default to General
- Missing destination folders → auto-created
- Empty inbox → system remains idle

---

## Out of Scope (Current Version)

- Machine learning-based classification
- OCR for scanned documents
- Browser-level download interception
- Graphical user interface

---

## Planned Enhancements

- OCR integration for images and scanned PDFs
- Configurable rule engine using JSON/YAML
- ML-based classification for ambiguous files
- Lightweight UI or system tray app
- Cloud storage integration
- Reprocessing logic for General folder

---

## AI Assistance Disclosure

AI tools were used as a development assistant, not as a code generator.

- Used for:
  - Architectural discussion
  - Edge case analysis
  - Documentation refinement
  - Debugging guidance

- All logic, structure, and implementation decisions were:
  - Thought through manually
  - Iteratively tested
  - Integrated by the developer

AI Model Used: ChatGPT (GPT-5.2)  
Role: Conceptual guidance and technical assistance

---

## Development Timeline

- **Day 1:** Problem analysis & initial design
- **Day 2:** Rule-based course detection
- **Day 3:** PDF content analysis integration
- **Day 4:** Subfolder classification & logging
- **Day 5:** Edge case handling & watchdog integration
- **Day 6:** Demo creation, documentation, and deployment

---

© 2026 Sukhitha Bovithanthri.

This document describes an original academic project developed by the author. All concepts, system design decisions, implementations, and documentation were created through independent reasoning and experimentation.




