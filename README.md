# Python Projects: File Organizer & Koch Snowflake Fractal

This repository contains two Python scripts demonstrating recursive algorithms and file system manipulation.

---

## Project 1: Recursive File Organizer

A script that recursively traverses a source directory, copies all files into a destination directory, and organizes them into subfolders based on file extension.

### Usage

Run the script with:

```bash
python task1.py <source_directory> [destination_directory]
```

### Arguments

| Argument                    | Description                                        | Default |
|----------------------------|----------------------------------------------------|---------|
| `<source_directory>`       | The starting directory for recursive traversal.    | Required |
| `[destination_directory]`  | Directory where sorted files will be copied.       | `dist`  |

### Key Features

- **Argument parsing** using `argparse`
- **Recursive traversal** with `recursive_copy`
- **Automatic sorting** into subfolders by file extension  
- **Handling files without extensions** (`no_extension/`)
- **Robust error handling** using `try...except` blocks

---

## Project 2: Koch Snowflake Fractal

A Python script that uses the `turtle` library to draw the Koch Snowflake fractal based on a user-defined recursion level.

### Running the Program

```bash
python task2.py
```

The script will prompt you for a recursion level (e.g., `0` for a triangle, `3–5` for a detailed fractal).