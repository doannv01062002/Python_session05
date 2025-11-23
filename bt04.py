import os

def check_file_existence():
    filename = input("Enter the filename to check: ")
    
    if os.path.exists(filename):
        print("File đã tồn tại.")
    else:
        print("File không tồn tại.")

if __name__ == "__main__":
    check_file_existence()
