
import yt_dlp
import json
from pathlib import Path


# Read previously extracted playlist metadata
with open("data/playlist_metadata.json", "r", encoding="utf-8") as file:
    playlist_data = json.load(file)


# Create audio storage folder
audio_folder = Path("data/audio")
audio_folder.mkdir(parents=True, exist_ok=True)


# Download only the first video for initial testing
MAX_VIDEOS = 1

videos = playlist_data["videos"][:MAX_VIDEOS]


# yt-dlp configuration
ydl_opts = {
    "format": "bestaudio/best",

    "outtmpl": str(audio_folder / "%(id)s.%(ext)s"),

    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }
    ],

    "ignoreerrors": True,
    "noplaylist": True
}


# Download audio

# Download audio
with yt_dlp.YoutubeDL(ydl_opts) as ydl:

    for video in videos:

        video_url = f"https://www.youtube.com/watch?v={video['video_id']}"

        print("\nDownloading:", video["title"])
        print("URL:", video_url)

        result = ydl.download([video_url])

        if result == 0:
            print("Download successful!")
        else:
            print("Download failed!")

print("\nAudio downloading process completed!")

