
import yt_dlp
import json
from pathlib import Path


# Read playlist metadata
with open("data/playlist_metadata.json", "r", encoding="utf-8") as file:
    playlist_data = json.load(file)


# Create audio storage folder
audio_folder = Path("data/audio")
audio_folder.mkdir(parents=True, exist_ok=True)


# Select ALL videos from the playlist
videos = playlist_data["videos"]

print("Total videos:", len(videos))


# yt-dlp configuration
ydl_opts = {
    "format": "bestaudio/best",
    "cookiefile": "cookies.txt",
    "remote_components": ["ejs:github"],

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
with yt_dlp.YoutubeDL(ydl_opts) as ydl:

    for index, video in enumerate(videos, start=1):

        video_id = video["video_id"]
        video_url = f"https://www.youtube.com/watch?v={video_id}"

        audio_path = audio_folder / f"{video_id}.mp3"

        print(f"\n[{index}/{len(videos)}] Processing: {video['title']}")

        # Skip already downloaded audio
        if audio_path.exists():
            print("Audio already exists. Skipping.")
            continue

        print("Downloading:", video_url)

        ydl.download([video_url])

print("\nAudio downloading process completed!")

