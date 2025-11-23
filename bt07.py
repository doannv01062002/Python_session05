from pathlib import Path

def list_txt_files():
    current_dir = Path('.')
    
    for file_path in current_dir.iterdir():
        if file_path.is_file() and file_path.suffix == '.txt':
            print(file_path.name)

if __name__ == "__main__":
    list_txt_files()
