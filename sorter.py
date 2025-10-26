#!/usr/bin/env python3
# sorter.py
# CS50 Final Project: FileSorter CLI
# Author: Renaud Fournier (Mustafi0 on github)
# Description:
#   Command line program that organizes files in a directory either:
#     - alphabetically by first letter (A-Z) with natural numeric order, or
#     -  by file type (extension).
#   Hidden files are ignored and high level files are moved safely without overwriting.

import argparse
import os
import re
import shutil
import string
from pathlib import Path
from typing import Callable, Iterable, List, Tuple

# ---------------------------- CONSTANTS ---------------------------- #
# Define configuration values and defaults used throughout the program.

OTHER_BUCKET = "_"  # Folder for names not starting with A-Z

# ---------------------------- UTILITIES ---------------------------- #
# Utility helper functions for sorting and path handling.

def natural_key(name: str) -> List[object]:
    """
    Split a filename into text and integer parts to enable natural numeric sorting.
    Example: 'file2.txt' < 'file10.txt'
    """
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", name)]

def is_hidden(p: Path) -> bool:
    """Return True if file is hidden (starts with a dot)."""
    return p.name.startswith(".")

def unique_dest(dst: Path) -> Path:
    """
    Ensure destination filename is unique by appending -1, -2, ... if needed.
    Prevents accidental overwrites when moving files.
    """
    if not dst.exists():
        return dst
    stem, suf = dst.stem, dst.suffix
    i = 1
    while True:
        candidate = dst.with_name(f"{stem}-{i}{suf}")
        if not candidate.exists():
            return candidate
        i += 1
def gather_files(root: Path) -> List[Path]:
    """
    Collect a list of all non-hidden, top-level files inside the target directory.
    Sorted using natural order for consistency.
    """
    files = [f for f in root.iterdir() if f.is_file() and not is_hidden(f)]
    return sorted(files, key=lambda f: natural_key(f.name))

# ---------------------------- BUCKET FUNCTIONS ---------------------------- #
# Determine which folder each file should be sorted into.

def bucket_alpha(name: str) -> str:
    """Return a folder letter (A-Z) or '_' if filename starts with another character."""
    if not name:
        return OTHER_BUCKET
    first = name[0].upper()
    return first if first in string.ascii_uppercase else OTHER_BUCKET

def bucket_type(p: Path) -> str:
    """Return file extension folder (e.g., 'txt', 'pdf') or 'no_ext' if none."""
    ext = p.suffix.lower().lstrip(".")
    return ext if ext else "no_ext"

# ---------------------------- CORE SORTING LOGIC ---------------------------- #
# Functions that create move plans, display actions, and execute file moves.

# Tuple type alias: (source file, destination folder, final destination path)
MovePlan = List[Tuple[Path, Path, Path]]

def plan_moves(root: Path, files: Iterable[Path], bucket_fn: Callable[[Path], str]) -> MovePlan:
    """Generate a list of planned moves before executing them."""
    moves: MovePlan = []
    for f in files:
        folder = bucket_fn(f)
        dest_dir = root / folder
        dest = unique_dest(dest_dir / f.name)
        # Skip files that are already organized correctly
        if f.parent == dest_dir and f.name == dest.name:
            continue
        moves.append((f, dest_dir, dest))
    return moves

def print_plan(root: Path, moves: MovePlan) -> None:
    """Print all planned moves in an aligned, easy-to-read format."""
    if not moves:
        print("Nothing to move (already organized).")
        return
    print(f"Planned moves: {len(moves)}")
    width = max((len(src.name) for src, _, _ in moves), default=10)
    for src, dest_dir, _ in moves:
        print(f"- {src.name:<{width}}  ->  {dest_dir.name}/")

def execute_moves(moves: MovePlan) -> int:
    """
    Execute all planned moves safely.
    Returns the number of files successfully moved.
    """
    moved = 0
    for src, dest_dir, dest in moves:
        try:
            dest_dir.mkdir(exist_ok=True)
            safe_dest = unique_dest(dest)  # re-check uniqueness
            shutil.move(str(src), str(safe_dest))
            moved += 1
        except Exception as e:
            print(f"Warning: Could not move '{src.name}': {e}")
    return moved

def sort_by(root: Path, mode: str, dry_run: bool, quiet: bool) -> None:
    """Sort files according to the selected mode (alpha or type)."""
    files = gather_files(root)
    if not files:
        print("No files found.")
        return

    # Choose sorting mode and corresponding folder generator
    if mode == "alpha":
        bucket_fn = lambda p: bucket_alpha(p.name)
        label = "alpha (natural order)"
    elif mode == "type":
        bucket_fn = bucket_type
        label = "type (extension)"
    else:
        print("Invalid mode.")
        return

    # Create move plan
    moves = plan_moves(root, files, bucket_fn)

    # Display the plan unless quiet mode is active
    if not quiet:
        print_plan(root, moves)

    # Dry run mode - preview only
    if dry_run or not moves:
        if dry_run:
            print("\n(DRY RUN) No changes made.")
        return

    # Execute actual file moves
    count = execute_moves(moves)
    print(f"\nSorted {count} file(s) by '{label}'.")

# ---------------------------- COMMAND-LINE INTERFACE ---------------------------- #
# Parse command-line arguments and handle user input.

def build_parser() -> argparse.ArgumentParser:
    """Build and return an ArgumentParser with all CLI options."""
    epilog = (
        "Examples:\n"
        "  python3 sorter.py ~/Downloads --dry-run\n"
        "  python3 sorter.py ~/Downloads                # alpha (A-Z)\n"
        "  python3 sorter.py ~/Downloads --by type      # by extension\n"
    )
    p = argparse.ArgumentParser(
        prog="sorter",
        description="Organize top-level files in a folder by first letter (A-Z) or by type (extension).",
        epilog=epilog,
        formatter_class=argparse.RawTextHelpFormatter,
    )
    p.add_argument("path", help="Target directory to organize")
    p.add_argument(
        "--by", choices=["alpha", "type"], default="alpha",
        help="Sorting mode: 'alpha' (default) or 'type'"
    )
    p.add_argument(
        "--dry-run", action="store_true",
        help="Preview planned moves without changing files"
    )
    p.add_argument(
        "--quiet", action="store_true",
        help="Hide individual file actions; show only summary"
    )
    return p

def main() -> None:
    """Program entry point."""
    args = build_parser().parse_args()
    root = Path(args.path).expanduser().resolve()

    # Validate directory path
    if not root.is_dir():
        print(f"Error: '{root}' is not a directory.")
        return

    # Execute sorting with chosen parameters
    sort_by(root, args.by, args.dry_run, args.quiet)

# ---------------------------- EXECUTION ENTRY POINT ---------------------------- #
# Ensures main() runs only when file is executed directly.

if __name__ == "__main__":
    main()
