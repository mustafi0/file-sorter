# FileSorter CLI

#### Video Demo: https://youtu.be/jDqqk_HvLvc

#### Author: Renaud Fournier

#### GitHub: https://github.com/mustafi0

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

# ADD ON AND EXPLANATION (did use a bit of ai for wording)/ i am french so

Design Choices and Architecture

When designing FileSorter, my goal was to create a clean, reliable, and readable command-line program that could organize any folder without risk of overwriting files. I chose Python because it is the same language used throughout the later weeks of CS50x and offers strong built-in libraries like os, pathlib, argparse, and shutil. These modules allowed me to handle files and folders safely while keeping the code compact and clear.

One of the main design choices was to separate the code into logical sections: gathering files, determining their destination folders, planning the moves, and then executing them. This modular approach makes the program easier to understand, debug, and expand in the future. For example, if I ever wanted to sort files by creation date or size, I could easily add a new sorting mode without changing the entire structure.

I also designed the script to be non-destructive. If a file with the same name already exists in the destination folder, FileSorter automatically renames the new file by adding a suffix like -1 or -2. This prevents data loss and ensures that no existing files are overwritten. The function unique_dest() handles this check by looping until it finds a filename that does not already exist.

Another decision was to use a “dry run” mode. This allows the user to preview what will happen before any files are actually moved. It was especially useful during testing and helps prevent mistakes. I also chose to ignore hidden files such as .DS_Store or configuration files that begin with a dot, since most users don’t want these to be reorganized.

⸻

Development Process and Challenges

The development process for FileSorter was both educational and rewarding. I started by creating simple scripts that could list and print all files in a directory. Once that worked, I gradually added the sorting logic and error handling. The hardest part was getting used to building a fully functional command-line interface that accepted arguments like --by, --quiet, and --dry-run.

The argparse module was one of the biggest learning moments for me. It made the program feel professional, with help text, examples, and automatic validation. I learned how real command-line tools are structured and how to write scripts that are flexible for different use cases.

Another challenge was handling natural sorting. Regular alphabetical sorting would incorrectly place file10.txt before file2.txt. I learned about natural order sorting, which separates digits and letters so that numbers are compared numerically. I implemented this using the regular expression re.split(r"(\d+)", name) so that filenames are split into alternating text and number parts.

I also spent time making sure the program handled unusual cases, such as files with no extensions, uppercase letters, and symbols. Each test run involved creating dummy folders with mixed content like .png, .docx, .txt, and .jpg files. The dry-run mode was extremely helpful in confirming that the program would move everything correctly before performing actual operations.

⸻

Lessons Learned

This project taught me a lot about the importance of planning before coding. I learned how to separate concerns in a program, how to handle exceptions safely, and how to design with the user in mind. CS50 emphasized thinking algorithmically, and I used that mindset when planning out the structure of this tool.

I also gained a better understanding of file systems, path management, and Python’s object-oriented design. The idea of using small, focused functions came from what I learned earlier in CS50—especially the C problem sets where every function had a clear and limited purpose. Translating that discipline into Python helped me create code that was more organized and maintainable.

Another lesson was about testing and iteration. At first, I made mistakes such as overwriting files or moving the wrong directory. But each error taught me how to write safer, more predictable code. The result is a program that I can trust to handle real folders on my own computer.

⸻

Future Improvements

There are several ways this project could grow. I would like to add recursive sorting, so that subdirectories are also organized automatically. Another idea is to create an undo feature that reverses the last set of file moves, in case a user sorts the wrong folder. Logging every move into a text file would also be helpful for tracking what was changed.

I could also expand the sorting modes to include sorting by file size, modification date, or even custom tags defined by the user. Eventually, I would like to build a simple graphical interface for users who prefer drag-and-drop functionality rather than command-line work.

⸻

Reflection on CS50

Completing this project made me appreciate how far I’ve come since Week 0. When I started CS50, I had never written a complete program on my own. Now I can take an idea, design it step by step, write it, test it, and share it publicly. This final project helped me realize how much I’ve learned about problem-solving, organization, and persistence.

CS50 taught me more than just programming. It taught me discipline, patience, and attention to detail. It also gave me confidence in understanding code at a deeper level. The debugging habits, clarity in writing functions, and documentation skills I developed throughout the course all came together here.

I used ChatGPT to assist me in reformatting, clarifying Python syntax, and organizing code cleanly, but I fully understood and implemented every component myself. This collaboration helped me work more efficiently while still learning and taking full ownership of the logic and design.

