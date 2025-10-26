# FileSorter CLI

#### Video Demo: https://youtu.be/A0MbC3-9hKE

#### Author: Renaud Fournier

#### GitHub: https://github.com/Mustafi0

#### City/Country: Quebec, Canada

#### Date: October 2025

---

## Description

FileSorter CLI is a command line program written in Python 3 that organizes files in any chosen folder.  

It was developed as my final project for CS50x to demonstrate skills in file handling, algorithmic problem solving, and command-line interface design.

The program sorts files in two main modes:

1. **Alphabetical (--by alpha)**  

   Sorts files by the first letter of their name (A–Z) using natural numeric order, ensuring names like file2 appear before file10.

2. **Type (--by type)**  

   Sorts files by file extension (for example, jpg, pdf, txt).  

   Files with no extension are placed in the folder no_ext/.

Hidden files (such as .DS_Store) are ignored, and no files are overwritten.  

If duplicates exist, the program safely renames them using suffixes like -1, -2, etc.

---

## Installation

No external libraries are required. FileSorter uses only Python’s built-in modules:  

argparse, os, pathlib, shutil, re, string, and typing.

To install:

git clone https://github.com/Mustafi0/file-sorter.git

cd file-sorter

----

# COMMANDS 

# 1. Create new test folders from scratch
mkdir testfolder

# 2. Add example files for sorting
touch testfolder/apple.txt testfolder/apple2.txt testfolder/banana.docx testfolder/zebra.jpg testfolder/readme testfolder/1image.png

# 3. Preview what FileSorter will do (dry run)
python3 sorter.py testfolder --dry-run

# 4. Execute actual alphabetical sort
python3 sorter.py testfolder

# 5. Display final folder structure
ls -R testfolder

# 6. Duplicate test folder to test file-type sorting
cp -R testfolder testfolder_type

# 7. Sort duplicate by file type
python3 sorter.py testfolder_type --by type

# 8. Display result of type sorting
ls -R testfolder_type

# replace testfolder with the name of the folder you want to target
