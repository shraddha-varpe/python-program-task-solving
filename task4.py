import os
import shutil

source_folder = "source"
destination_folder = "destination"

if not os.path.exists(source_folder):
    os.makedirs(source_folder)

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

count = 0

for filename in os.listdir(source_folder):
    if filename.endswith(".jpg"):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)

        shutil.move(source_path, destination_path)
        count += 1

print(count, "JPG files moved successfully!")