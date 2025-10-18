import os

def rename_files_in_folder(folder_path, part_to_remove):
    # List all files in the folder
    for filename in os.listdir(folder_path):
        # Skip directories
        if os.path.isdir(os.path.join(folder_path, filename)):
            continue
        
        # If the part to remove is found in the filename
        if part_to_remove in filename:
            # Create the new filename by removing the part
            new_filename = filename.replace(part_to_remove, "")
            
            # Construct the full file paths
            old_file = os.path.join(folder_path, filename)
            new_file = os.path.join(folder_path, new_filename)
            
            # Rename the file
            os.rename(old_file, new_file)
            print(f'Renamed: {filename} -> {new_filename}')

# Example usage:
folder_path = "C:\\Users\\Gauthamkrishna S V\\Downloads\\rename_music"  # Replace with the folder path
part_to_remove = " SpotiDownloader.com - "   # Replace with the part you want to remove

rename_files_in_folder(folder_path, part_to_remove)
