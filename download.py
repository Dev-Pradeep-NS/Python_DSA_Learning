import os

import yt_dlp

url = "https://www.youtube.com/watch?v=mse1pnNsu2U&list=RDmse1pnNsu2U&start_radio=1"
dest = "./songs"

ydl_opts = {
    "format": "bestaudio/best",
    "outtmpl": os.path.join(dest, "%(title)s.%(ext)s"),
    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }
    ],
    "keepvideo": False,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("✅ Successfully downloaded as mp3")
