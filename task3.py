import os
import shutil

source_folder = "images"

new_folder = "jpg_files"

files = os.listdir(source_folder)

for item in files:

    if item.endswith(".jpg"):

        old_path = os.path.join(source_folder, item)

        new_path = os.path.join(new_folder, item)

        shutil.move(old_path, new_path)

print("All jpg files moved successfully")