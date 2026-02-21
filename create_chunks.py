import os
os.environ["KMP_DUPLICATE_LIB_OK"]="TRUE"
import whisper
import json


model = whisper.load_model("base")
print("loaded")

audios=os.listdir("audios")
for audio in audios:
    num=audio[1:4]
    title=audio[6:-9]
    print(num,title)
    result=model.transcribe(audio=f"audios/{audio}",language="hi",task="translate",word_timestamps=False)

    chunks=[]
    for segment in result["segments"]:
        chunks.append({"video_number":num,"video_name":title,"start":segment["start"],"end":segment["end"],"text":segment["text"]})
    
    with open(f"jsons/{audio}.json","w") as f:
        json.dump(chunks,f)