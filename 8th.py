import os

# Get the path from the user (optional)
path = input("Enter the directory path (leave blank for current directory): ") or "."

try:
    contents = os.listdir(path)
    print(f"\nContents of '{path}':")
    for item in contents:
        print(item)
except FileNotFoundError:
    print("The directory does not exist.")
except PermissionError:
    print("Permission denied to access the directory.")
