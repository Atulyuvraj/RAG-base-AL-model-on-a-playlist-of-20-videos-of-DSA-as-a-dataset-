import os
import subprocess


files=os.listdir("videos")


for file in files:
    tutorial=str(file.split(","))
    tutorial_num=tutorial[1:5]
    tutorial_name=tutorial[5:-1]
    
    subprocess.run(["ffmpeg","-i",f"videos/{file}",f"audios/{tutorial_num}_{tutorial_name}.mp3"])