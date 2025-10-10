import yt_dlp
import os

url = "https://www.youtube.com/watch?v=L14IOgWkqTU&list=PL6UF21WF9sQNOBmjl5smjEUAC6osSTavO"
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
