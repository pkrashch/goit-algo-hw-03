import argparse
from pathlib import Path
import shutil
import logging
import sys

# Configure logging for error output
logging.basicConfig(level=logging.ERROR, format='%(levelname)s: %(message)s')

def recursive_copy(source_path: Path, destination_path: Path):
    """
    Recursively iterates through files in the source directory,
    copies them to the destination directory, and sorts them by extension.
    """
    # Create the destination directory if it doesn't exist
    try:
        destination_path.mkdir(exist_ok=True, parents=True)
    except OSError as e:
        logging.error(f"Failed to create destination directory '{destination_path}': {e}")
        return

    try:
        # 1. Iterate through items in the source directory
        for element in source_path.iterdir():
            # 2. If the element is a directory, call the function recursively
            if element.is_dir():
                # Skip the destination directory if it's inside the source path
                if element == destination_path:
                    continue
                # Recursive call for the subdirectory
                print(f"-> Entering directory: {element.name}")
                recursive_copy(element, destination_path)
                print(f"<- Exiting directory: {element.name}")
            
            # 3. If the element is a file, copy it
            elif element.is_file():
                _copy_file(element, destination_path)

    # 4. Handle access exceptions
    except PermissionError:
        logging.error(f"Permission denied for directory or file: '{source_path}'")
    except FileNotFoundError:
        logging.error(f"Directory not found: '{source_path}'")
    except OSError as e:
        logging.error(f"General error processing directory '{source_path}': {e}")


def _copy_file(file_path: Path, destination_path: Path):
    """
    Copies a file to the corresponding subdirectory, named after its extension.
    """
    # Get the file extension (e.g., '.txt')
    # If the extension is missing, use 'no_extension'
    extension = file_path.suffix.lstrip('.') if file_path.suffix else 'no_extension'
    
    # Form the path to the subdirectory for this extension
    target_subdir = destination_path / extension
    
    # Form the final path for the copied file
    target_file_path = target_subdir / file_path.name

    try:
        # Create the subdirectory if it doesn't exist
        target_subdir.mkdir(exist_ok=True)
        
        # 3. Copy the file
        shutil.copy2(file_path, target_file_path) # copy2 preserves file metadata
        print(f"   Copying: '{file_path.name}' -> '{extension}/'")
    
    # 4. Handle exceptions
    except PermissionError:
        logging.error(f"Permission denied while copying file: '{file_path.name}'")
    except shutil.Error as e:
        logging.error(f"Error copying file '{file_path.name}': {e}")
    except OSError as e:
        logging.error(f"General error processing file '{file_path.name}': {e}")


def main():
    # 1. Argument Parsing
    parser = argparse.ArgumentParser(description="Recursively copies and sorts files by extension.")
    parser.add_argument("source_dir", 
                        type=str, 
                        help="Path to the source directory.")
    parser.add_argument("destination_dir", 
                        type=str, 
                        nargs='?', # Argument is optional
                        default="dist", # Default value
                        help="Path to the destination directory (default: 'dist').")

    args = parser.parse_args()

    # Create Path objects for convenience
    source = Path(args.source_dir)
    destination = Path(args.destination_dir)
    
    print(f"\nStarting copy and sort operation...")
    print(f"Source Directory: {source.resolve()}")
    print(f"Destination Directory: {destination.resolve()}")
    print("-" * 30)

    if not source.is_dir():
        print(f"Error: Source directory '{source}' not found or is not a directory.")
        sys.exit(1)

    # Start the recursive processing
    recursive_copy(source, destination)

    print("-" * 30)
    print(f"Copying finished. Check the contents of the directory '{destination}'")

if __name__ == "__main__":
    main()