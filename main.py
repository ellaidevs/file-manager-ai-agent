from pathlib import Path 
import shutil
import subprocess

WORKSPACE = (Path.home() / "code" / "file-manager-test-data").resolve()
WORKSPACE.mkdir(exist_ok=True)

def validate_path(path):
    target = (WORKSPACE / path).resolve()

    if not target.is_relative_to(WORKSPACE):
        raise PermissionError("Access outside workspace denied.")

    return target
    
def list_files(folder_path="."):
    return [
        file.name for file in validate_path(folder_path).iterdir()
        if file.is_file()
    ]

def read_file(file_path):
    try:
        return validate_path(file_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return "Error: File not found."
    except PermissionError:
        return "Error: Permission denied."

def create_folder(folder_path):
    try:
        folder = validate_path(folder_path)
        folder.mkdir(parents=True, exist_ok=True)
        return "Folder created successfully."
    except PermissionError:
        return "Error: Permission denied."

def write_file(file_path, content):
    try:
        file = validate_path(file_path)

        with file.open("x", encoding="utf-8") as f:
            f.write(content)

        return "File created successfully."

    except FileExistsError:
        return "Error: File already exists."

    except PermissionError:
        return "Error: Permission denied."

    except FileNotFoundError:
        return "Error: Parent folder not found."


def list_directory(folder_path="."):
    try:
        folder = validate_path(folder_path)
        return [
            {
                "name": item.name,
                "type": "symlink" if item.is_symlink() else
                        "folder" if item.is_dir() else "file"
            }
            for item in folder.iterdir()
        ]
    except PermissionError:
        return "Error: Permission denied."
    except FileNotFoundError:
        return "Error: Folder not found."
    except NotADirectoryError:
        return "Error: Not a folder."


def move_file(source_path, destination_path):
    try:
        source = validate_path(source_path)
        destination = validate_path(destination_path)

        if source == WORKSPACE:
            return "Error: Cannot move workspace."

        if not source.exists():
            return "Error: Source not found."

        if destination.exists():
            return "Error: Destination already exists."

        shutil.move(str(source), str(destination))

        return "Moved successfully."

    except PermissionError:
        return "Error: Permission denied."

    except OSError as e:
        return f"Error: {e}"


def rename_file(file_path, new_name):
    try:
        source = validate_path(file_path)

        if new_name in ("", ".", "..") or Path(new_name).name != new_name:
            return "Error: Invalid name."

        destination = source.parent / new_name

        return move_file(source, destination)

    except PermissionError:
        return "Error: Permission denied."

def open_folder(folder_path="."):
    try:
        folder = validate_path(folder_path)

        if not folder.is_dir():
            return "Error: Folder not found."

        subprocess.run(["open", str(folder)], check=True)

        return "Folder opened successfully."

    except PermissionError:
        return "Error: Permission denied."

    except (subprocess.CalledProcessError, OSError) as e:
        return f"Error: {e}"


def delete_path(path):
    try:
        target = validate_path(path)

        if target == WORKSPACE:
            return "Error: Cannot delete workspace."

        if not target.exists():
            return "Error: Path not found."

        confirmation = input(f"Permanently delete {target}? (yes/no): ")

        if confirmation.strip().lower() != "yes":
            return "Deletion cancelled."

        if target.is_dir():
            target.rmdir()
        else:
            target.unlink()

        return "Deleted successfully."

    except PermissionError:
        return "Error: Permission denied."

    except OSError as e:
        return f"Error: {e}"

