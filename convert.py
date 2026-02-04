# This script converts a directory of Apple Lossless .mp4 files to .flacs

import subprocess
import os

music_dir = os.listdir()

def convert_file (filename):
    filename_2 = os.path.splitext(filename)[0] + ".flac"
    cmd = ["ffmpeg", "-i", filename, "-acodec", "flac", filename_2, "-vcodec", "copy"]
    subprocess.run(cmd)

def convert_files():
    for a in music_dir:
        if os.path.splitext(a)[1] == ".m4a":
            convert_file(a)

answer = input ("Would you like to convert the mp4 files to flac in this directory? (y/n): ")

if answer == "y":
    convert_files()
