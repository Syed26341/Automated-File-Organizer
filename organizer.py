import os
import shutil

try:
    # Get the folder path from the user
    folder_path = input("Enter the folder path to organize: ")

    # Check if the folder exists
    if not os.path.isdir(folder_path):
        print("Please enter a valid folder path e.g. /home/user/Downloads/")
        exit()

    # Get the list of files in the folder
    files = os.listdir(folder_path)

    print("Organizing files...")

    # Create a dictionary to map file extensions to folder names
    folderDict = {
        ".pdf": "PDFs",
        ".docx": "Word Documents",
        ".xlsx": "Excel Spreadsheets",
        ".jpg": "Images",
        ".jpeg": "Images",
        ".png": "Images",
        ".txt": "Text Files",
        ".mp4": "Videos",
        ".mp3": "Audios",
        ".zip": "Archives",
        ".rar": "Archives",
        ".exe": "Programs",
        ".dll": "Programs",
        ".py": "Python Scripts",
        ".sql": "Database Files",
        ".ttf": "Fonts",
        ".csv": "CSV Files",
        ".md": "Markdown Files",
    }

    # Move files to their respective folders
    for file in files:
        # Get the file extension
        file_path = os.path.join(folder_path, file)

        # Check if the file exists
        if os.path.isfile(file_path):
            file_extension = os.path.splitext(file)[1].lower()

            # Check if the file extension is in the dictionary
            if file_extension in folderDict:
                print(f"Moving {file} to {folderDict[file_extension]}")
                destination_folder = os.path.join(folder_path, folderDict[file_extension])

                # Create the folder if it doesn't exist
                if not os.path.exists(destination_folder):
                    # Create the destination folder
                    print(f"Creating folder: {destination_folder}")
                    os.makedirs(destination_folder)

                # Move the file to the destination folder
                shutil.move(file_path, destination_folder)

    print("Files organized successfully.")
except FileNotFoundError as e:
    print(f"The specified folder path does not exist: {e}")
except PermissionError as e:
    print(f"Permission denied: {e}")
except Exception as e:
    print(f"An error occurred: {e}")

input("Press enter to exit...")
exit()
