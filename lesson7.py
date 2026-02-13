deleted_file="fake_file.txt"
import os
try:
    os.remove(deleted_file)
    print(f"we are deleting {deleted_file}...")
except FileNotFoundError:
    print(f"Error, the {deleted_file} not found")
    
except PermissionError:
    print(f"you don't have permission to delete {deleted_file}")