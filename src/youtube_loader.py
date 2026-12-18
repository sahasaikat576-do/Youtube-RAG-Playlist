
import yt_dlp
import json
from pathlib import Path


def extract_playlist_info(playlist_url):

    # Configuration for yt-dlp
    ydl_opts = {
        "extract_flat": "in_playlist",
        "skip_download": True,
        "quiet": True,
        "ignoreerrors": True
    }

    # Connect to YouTube and extract playlist information
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        playlist_info = ydl.extract_info(
            playlist_url,
            download=False
        )

    if not playlist_info:
        print("Unable to extract playlist information.")
        return

    # Get playlist title
    playlist_title = playlist_info.get("title", "Unknown Playlist")

    # Get individual videos
    entries = playlist_info.get("entries", [])

    videos = []

    for entry in entries:

        if entry is None:
            continue

        video_id = entry.get("id")

        if not video_id:
            continue

        video = {
            "video_id": video_id,
            "title": entry.get("title", "Unknown Title"),
           "url": f"https://www.youtube.com/watch?v={video_id}",
            "duration": entry.get("duration")
        }

        videos.append(video)

    # Save extracted information
    Path("data").mkdir(exist_ok=True)

    output = {
        "playlist_title": playlist_title,
        "total_videos": len(videos),
        "videos": videos
    }

    with open("data/playlist_metadata.json", "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4, ensure_ascii=False)

    print("\nPlaylist:", playlist_title)
    print("Total videos:", len(videos))

    


if __name__ == "__main__":

    playlist_url = input("Enter YouTube Playlist URL: ")

    extract_playlist_info(playlist_url)
