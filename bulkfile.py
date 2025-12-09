import os
import sys

def bulk_rename(directory, prefix="", suffix="", start_num=1, number_padding=3):
    """
    Renames all files in the given directory with the specified prefix, suffix, and numbering.
    
    Args:
        directory (str): Path to the folder containing files.
        prefix (str): Text to add before the filename.
        suffix (str): Text to add after the filename (before extension).
        start_num (int): Starting number for sequential renaming.
        number_padding (int): Number of digits for numbering (e.g., 3 -> 001, 002).
    """
    try:
        if not os.path.exists(directory):
            print(f"Error: Directory '{directory}' does not exist.")
            return
        
        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
        
        if not files:
            print("No files found in the directory.")
            return
        
        files.sort()  # Sort for consistent renaming order
        
        for idx, filename in enumerate(files, start=start_num):
            name, ext = os.path.splitext(filename)
            new_name = f"{prefix}{str(idx).zfill(number_padding)}{suffix}{ext}"
            src = os.path.join(directory, filename)
            dst = os.path.join(directory, new_name)
            
            # Avoid overwriting existing files
            if os.path.exists(dst):
                print(f"Skipping '{filename}' → '{new_name}' (already exists)")
                continue
            
            os.rename(src, dst)
            print(f"Renamed: '{filename}' → '{new_name}'")
        
        print("\n✅ Bulk rename completed successfully.")
    
    except PermissionError:
        print("Error: Permission denied. Try running with appropriate permissions.")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    # CLI usage: python bulk_rename.py <directory> <prefix> <suffix> <start_num> <padding>
    if len(sys.argv) < 2:
        print("Usage: python bulk_rename.py <directory> [prefix] [suffix] [start_num] [padding]")
        sys.exit(1)
    
    directory = sys.argv[1]
    prefix = sys.argv[2] if len(sys.argv) > 2 else ""
    suffix = sys.argv[3] if len(sys.argv) > 3 else ""
    start_num = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    padding = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    
    bulk_rename(directory, prefix, suffix, start_num, padding)
