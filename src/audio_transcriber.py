
import whisper
import json
from pathlib import Path

# Define input and output folders
audio_folder = Path("data/audio")
transcript_folder = Path("data/transcripts")

transcript_folder.mkdir(parents=True, exist_ok=True)

# Read playlist metadata
with open("data/playlist_metadata.json", "r", encoding="utf-8") as file:
    playlist_data = json.load(file)

# Create a lookup using video IDs
video_lookup = {
    video["video_id"]: video
    for video in playlist_data["videos"]
}

# Load Whisper model
print("Loading Whisper model...")
model = whisper.load_model("base")

# Process each MP3 file
for audio_path in audio_folder.glob("*.mp3"):

    video_id = audio_path.stem
    output_path = transcript_folder / f"{video_id}.json"

    # Skip already transcribed videos
    if output_path.exists():
        print("Already completed. Skipping:", video_id)
        continue

    video_info = video_lookup.get(video_id, {})

    print("\nTranscribing:", video_info.get("title", video_id))

    # Convert audio into text
    result = model.transcribe(
        str(audio_path),
        verbose=False
    )

    # Store transcript and timestamps
    transcript = {
        "video_id": video_id,
        "title": video_info.get("title", "Unknown Title"),
        "language": result.get("language"),
        "text": result.get("text", ""),
        "segments": [
            {
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"]
            }
            for segment in result["segments"]
        ]
    }

    # Save transcript
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(transcript, file, indent=4, ensure_ascii=False)

    print("Transcript saved:", output_path)

print("\nTranscription completed!")


