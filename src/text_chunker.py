
import json
from pathlib import Path


# Input and output folders
transcript_folder = Path("data/transcripts")
chunk_folder = Path("data/chunks")

chunk_folder.mkdir(parents=True, exist_ok=True)


# Chunk configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

STEP_SIZE = CHUNK_SIZE - CHUNK_OVERLAP


# Process every transcript
for transcript_path in transcript_folder.glob("*.json"):

    print("\nProcessing:", transcript_path.name)

    # Read transcript JSON
    with open(transcript_path, "r", encoding="utf-8") as file:
        transcript = json.load(file)

    video_id = transcript["video_id"]
    title = transcript["title"]

    # Store words along with their timestamps
    word_records = []

    for segment in transcript["segments"]:

        words = segment["text"].strip().split()

        for word in words:

            word_records.append({
                "word": word,
                "start": segment["start"],
                "end": segment["end"]
            })

    # Create chunks
    chunks = []

    for start in range(0, len(word_records), STEP_SIZE):

        chunk_records = word_records[
            start : start + CHUNK_SIZE
        ]

        if not chunk_records:
            continue

        chunk_text = " ".join(
            record["word"] for record in chunk_records
        )

        chunk = {
            "chunk_id": f"{video_id}_{len(chunks)}",
            "video_id": video_id,
            "title": title,
            "start_time": chunk_records[0]["start"],
            "end_time": chunk_records[-1]["end"],
            "text": chunk_text
        }

        chunks.append(chunk)

    # Save chunks
    output_data = {
        "video_id": video_id,
        "title": title,
        "total_chunks": len(chunks),
        "chunks": chunks
    }

    output_path = chunk_folder / f"{video_id}_chunks.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            output_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Total words:", len(word_records))
    print("Total chunks:", len(chunks))
    print("Saved:", output_path)


print("\nText chunking completed!")
