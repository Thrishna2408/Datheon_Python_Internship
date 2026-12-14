import os
import shutil
from pathlib import Path
EXTENSION_MAP = {
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".pptx": "Documents",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".py": "Code",
    ".java": "Code",
    ".cpp": "Code",
    ".html": "Code",
    ".css": "Code",
    ".js": "Code"
}
def organize_files(folder_path):
    source = Path(folder_path)
    if not source.exists() or not source.is_dir():
        print("Error: Invalid folder path!")
        return
    moved = 0
    skipped = 0
    errors = 0
    print("\n===== FILE ORGANIZER =====")
    for entry in os.scandir(source):
        if not entry.is_file():
            continue
        file_path = Path(entry.path)
        category = EXTENSION_MAP.get(
            file_path.suffix.lower()
        )
        if category is None:
            skipped += 1
            continue
        destination_folder = source / category
        try:
            destination_folder.mkdir(
                exist_ok=True
            )
            destination = destination_folder / file_path.name
            # Avoid overwriting existing files
            counter = 1
            while destination.exists():
                new_name = (
                    f"{file_path.stem}_{counter}"
                    f"{file_path.suffix}"
                )
                destination = destination_folder / new_name
                counter += 1
            shutil.move(
                str(file_path),
                str(destination)
            )
            print(f"Moved: {file_path.name} -> {category}")
            moved += 1
        except (PermissionError, OSError) as error:
            print(f"Could not move {file_path.name}: {error}")
            errors += 1
    print("\n===== EXECUTION SUMMARY =====")
    print("Files relocated:", moved)
    print("Files skipped:", skipped)
    print("Errors:", errors)
    print("Organization completed!")
if __name__ == "__main__":
    test_folder = input(
        "Enter folder path to organize: "
    ).strip().strip('"')
    organize_files(test_folder)
