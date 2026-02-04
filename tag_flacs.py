# Tags flac files in the current directory with album cover art

import subprocess
import sys

def tag_flacs (picture):
    # import_pic = f"--import-picture-from=${picture}"
    cmd = ["metaflac",f"--import-picture-from=${picture}","*.flac"]
    subprocess.run(cmd)


if len(sys.argv) == 1:
    print ("Please enter the cover art filename.")
else:
    tag_flacs (sys.argv[1])


