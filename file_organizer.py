import os
import shutil
from pathlib import Path

def organize_files():
    print("=" * 50)
    print("     AUTOMATED FILE ORGANIZER")
    print("=" * 50)

    folder_path = input("Enter folder path to organize: ").strip()
    folder_path = Path(folder_path).expanduser()

    if not folder_path.is_dir():
        print("Error: Folder does not exist!")
        return

    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".doc", ".docx", ".txt"],
        "Videos": [".mp4", ".mkv", ".avi"],
        "Music": [".mp3", ".wav"],
        "Python": [".py"],
        "Others": []
    }

    files = [f for f in folder_path.iterdir() if f.is_file()]

    if not files:
        print("No files found in this folder.")
        return

    print("\nFiles found:", len(files))

    plan = []

    for file in files:
        category = "Others"

        for name, extensions in categories.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        destination = folder_path / category / file.name

        # Avoid overwriting existing files
        if destination.exists():
            print("Skipped:", file.name, "(already exists)")
            continue

        plan.append((file, destination, category))

    print("\n--- ORGANIZATION PREVIEW ---")

    for file, destination, category in plan:
        print(f"{file.name} -> {category}/")

    if not plan:
        print("No files available to organize.")
        return

    confirm = input("\nMove these files? (yes/no): ").strip().lower()

    if confirm != "yes":
        print("Operation cancelled. No files were moved.")
        return

    for file, destination, category in plan:
        destination.parent.mkdir(exist_ok=True)
        shutil.move(str(file), str(destination))
        print("Moved:", file.name, "->", category)

    print("\n" + "=" * 50)
    print("FILE ORGANIZATION COMPLETED SUCCESSFULLY!")
    print("=" * 50)


if _name_ == "_main_":
    organize_files()