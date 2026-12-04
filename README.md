# Python Downloads File Organizer

An automated Python script that cleans up messy Downloads folders by sorting files and loose directories into organized category folders.

## Features
- **Custom File Categories:** Automatically sorts files into `Documents`, `Images`, `Archives`, `Installers`, `Minecraft mods`, `3d Models`, `Audio`, and `Videos`.
- **Safe Dry-Run Mode:** Includes a `DRY_RUN` toggle to preview every file move in the terminal before modifying anything on disk.
- **Duplicate & System Protection:** Skips files that already exist in destination folders to prevent accidental overwrites, and ignores active downloads or Windows system files (`desktop.ini`).
- **Folder & Catch-All Routing:** Moves loose unzipped folders into `Folders/` and routes unrecognized file extensions into `Others/`.

## How to Use
1. Make sure you have **Python 3** installed on your computer.
2. Open `File_Organizer.py` and keep `DRY_RUN = True` to preview what will be moved.
3. Run the script in your terminal:
   ```bash
   python File_Organizer.py
   ```
4. Once you verify the terminal preview looks good, change `DRY_RUN = False` and run the script again to organize your Downloads folder.

## Built With
- Python 3 (`pathlib` and `shutil` standard libraries)
