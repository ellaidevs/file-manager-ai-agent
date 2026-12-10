from pathlib import Path 
    
    
def list_files(folder_path):
    return [
        file.name for file in Path(folder_path).iterdir()
        if file.is_file()
    ]

def read_file(file_path):
    return Path(file_path).read_text(encoding="utf-8")

file_path = input("Enter file path: ")
print(read_file(file_path))


