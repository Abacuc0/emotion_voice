'''
    This script extracts data from zip file and organize it
    into folder according to emotions
'''

import zipfile
import glob
import os

path_to_zip_file = "./data/Audio_Speech_Actors_01-24.zip"

data_path = "./data/"
extracted_path = data_path+"extracted/"

# Extract files in the zip file and store it in data_path/extracted
with zipfile.ZipFile(path_to_zip_file, 'r') as zip_ref:
    zip_ref.extractall(extracted_path)

# # Organize the files into folder according to the emotions

# # Create emotion directory
emotions = {
    "01": "neutral",
    "02": "calm",
    "03": "happy",
    "04": "sad",
    "05": "angry",
    "06": "fearful",
    "07": "disgust",
    "08": "surprised",
}

for emo, folder in emotions.items():
    os.makedirs(data_path+folder)

# get all files
files = glob.glob(extracted_path+"*/*.wav")


for file in files:
    # extract emotion according to filename identifier
    # convention
    emo = file.split("-")[2]

    new_name = data_path+emotions[emo]+"/"+file.split("\\")[2]
    # move the file into his emotion folder
    os.rename(file, new_name)

# delete extracted folder
for root, dirs, files in os.walk(extracted_path, topdown=False):
    for directory in dirs:
        dirpath = os.path.join(root, directory)
        # Check if the directory is empty
        if not os.listdir(dirpath):
            # Delete the empty directory
            os.rmdir(dirpath)
            print(f"Deleted empty directory: {dirpath}")
# delete the folder after have deleted all subdirectory
os.rmdir(extracted_path)
