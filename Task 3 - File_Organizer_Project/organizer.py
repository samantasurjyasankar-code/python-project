import shutil
from pathlib import Path

# File extension categories
FILE_CATEGORIES = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".c", ".cpp", ".java", ".html", ".css", ".js"],
}


def get_category(file_extension):

    for category, extensions in FILE_CATEGORIES.items():

        if file_extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):

    if not destination.exists():
        return destination

    counter = 1

    while True:

        new_name = destination.stem + f"_{counter}" + destination.suffix

        new_path = destination.with_name(new_name)

        if not new_path.exists():
            return new_path

        counter += 1


def organize_files(folder_path):

    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path!")
        return

    moved_files = 0
    skipped_files = 0

    print("\nStarting File Organization...")
    print("--------------------------------")

    for file in list(folder.iterdir()):

        if not file.is_file():
            continue

        try:

            extension = file.suffix.lower()

            category = get_category(extension)

            category_folder = folder / category

            category_folder.mkdir(exist_ok=True)

            destination = category_folder / file.name

            destination = get_unique_path(destination)

            shutil.move(str(file), str(destination))

            print(f"Moved: {file.name} -> {category}")

            moved_files += 1

        except PermissionError:
            print(f"Permission denied: {file.name}")
            skipped_files += 1

        except OSError as error:
            print(f"Could not move {file.name}: {error}")
            skipped_files += 1

    print("\n================================")
    print("     ORGANIZATION SUMMARY")
    print("================================")

    print("Total files moved:", moved_files)
    print("Files skipped:", skipped_files)

    print("\nFile organization completed!")


def main():

    print("\n================================")
    print("   AUTOMATED FILE ORGANIZER")
    print("================================")

    print("\nEnter the folder path to organize:")

    folder_path = input("Folder path: ").strip().strip('"')

    organize_files(folder_path)


if __name__ == "__main__":
    main()
