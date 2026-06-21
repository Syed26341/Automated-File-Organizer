# File Organizer

A simple Python script that automatically organizes files in a folder into categorized subfolders based on their file extensions.

## Features

* Automatically sorts files into folders by type.
* Creates destination folders if they don't already exist.
* Supports common file types including:

  * PDFs
  * Word Documents
  * Excel Spreadsheets
  * Images
  * Text Files
  * Videos
  * Audio Files
  * Archives
  * Programs
  * Python Scripts
  * Database Files
  * Fonts
  * CSV Files
  * Markdown Files
* Basic error handling for invalid paths and permission issues.

## Requirements

* Python 3.x

No external libraries are required. The script only uses Python's built-in modules:

* `os`
* `shutil`

## Installation

1. Download or clone this repository.

```bash
git clone <repository-url>
cd <repository-folder>
```

2. Ensure Python 3 is installed:

```bash
python --version
```

## Usage

Run the script:

```bash
python organizer.py
```

When prompted, enter the path of the folder you want to organize:

```text
Enter the folder path to organize: /home/user/Downloads
```

The script will scan the folder and move supported files into their respective categories.

### Example

Before:

```text
Downloads/
├── report.pdf
├── photo.jpg
├── notes.txt
└── script.py
```

After:

```text
Downloads/
├── PDFs/
│   └── report.pdf
├── Images/
│   └── photo.jpg
├── Text Files/
│   └── notes.txt
└── Python Scripts/
    └── script.py
```

## Supported File Types

| Extension         | Folder             |
| ----------------- | ------------------ |
| .pdf              | PDFs               |
| .docx             | Word Documents     |
| .xlsx             | Excel Spreadsheets |
| .jpg, .jpeg, .png | Images             |
| .txt              | Text Files         |
| .mp4              | Videos             |
| .mp3              | Audios             |
| .zip, .rar        | Archives           |
| .exe, .dll        | Programs           |
| .py               | Python Scripts     |
| .sql              | Database Files     |
| .ttf              | Fonts              |
| .csv              | CSV Files          |
| .md               | Markdown Files     |

## Error Handling

The script handles:

* Invalid folder paths
* Missing directories
* Permission errors
* Unexpected runtime exceptions

## Limitations

* Files with unsupported extensions are ignored.
* Existing files with the same name in the destination folder may cause move conflicts depending on the operating system.
* Subdirectories are not processed; only files in the selected folder are organized.

## Future Improvements

* Support for more file types.
* Recursive organization of subfolders.
* Custom categories through a configuration file.
* Duplicate file handling.
* GUI version using Tkinter or PyQt.

## License

This project is open-source and free to use for personal and educational purposes.
