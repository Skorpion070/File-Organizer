from pathlib import Path
import shutil

# SAFETY SWITCH: Keep True to preview first, then change to False to move files
DRY_RUN = False

# 1. Point directly to C:\Users\Matt\Downloads
folder_path = Path.home() / "Downloads"

if not folder_path.exists():
    print(f"Error: Could not find {folder_path}")
    exit()

# 2. Define your categories and extensions
Categories = {
    "Documents": [".txt", ".pdf", ".docx", ".csv", ".xlsx", ".htm", ".html"],
    "Images": [".jpg", ".png", ".jpeg", ".gif", ".webp", ".ico"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Installers": [".exe", ".dmg", ".msi", ".pkg", ".msix"],
    "Minecraft mods": [".jar"],
    "3d Models": [".stl", ".3mf", ".obj"],
    "Audio": [".mp3", ".wav", ".ogg", ".flac", ".m4a"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".webm"],
}

# Protect all category folders (including Others and Folders) so they don't get moved
protected_folders = list(Categories.keys()) + ["Folders", "Others"]

# System or in-progress files we should never move
ignored_files = ["desktop.ini"]
ignored_extensions = [".ini", ".crdownload", ".part", ".tmp"]

# 3. Loop through every item inside Downloads
for item in folder_path.iterdir():
    
    # Handle loose folders
    if item.is_dir():
        if item.name in protected_folders:
            continue

        dest_folder = folder_path / "Folders"
        dest_file = dest_folder / item.name

        if dest_file.exists():
            print(f"SKIPPED FOLDER (already exists): {item.name}")
            continue

        if DRY_RUN:
            print(f"[DRY RUN] Would move folder: {item.name} -> Folders/")
        else:
            dest_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest_file))
            print(f"MOVED FOLDER: {item.name} -> Folders/")
        continue

    # Skip system files and half-downloaded files
    file_ext = item.suffix.lower()
    if item.name.lower() in ignored_files or file_ext in ignored_extensions:
        continue

    # Check if the file matches a known category
    for folder_name, extensions in Categories.items():
        if file_ext in extensions:
            target_category = folder_name
            break
    else:
        # Runs only if NO category matched above
        target_category = "Others"

    # Move the file to its matched category (or Others)
    dest_folder = folder_path / target_category
    dest_file = dest_folder / item.name

    if dest_file.exists():
        print(f"SKIPPED (already exists): {item.name}")
        continue

    if DRY_RUN:
        print(f"[DRY RUN] Would move: {item.name} -> {target_category}/")
    else:
        dest_folder.mkdir(exist_ok=True)
        shutil.move(str(item), str(dest_file))
        print(f"MOVED: {item.name} -> {target_category}/")
