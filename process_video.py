#covert the vedios to mp3
import os
files=os.listdir("videos")
import subprocess


for f in files:
    file_name=f.split("-")[0]
    tutorial_num=f.split("-")[1].split(".")[0]
    print(file_name ,tutorial_num)
    subprocess.run(["ffmpeg","-i",f"videos/{f}",f"audios/{tutorial_num}_{file_name}.mp3"])

