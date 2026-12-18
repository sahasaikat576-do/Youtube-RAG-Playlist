
import json
import numpy as np

from pathlib import Path
from sentence_transformers import SentenceTransformer


# Input and output folders
chunk_folder = Path("data/chunks")
embedding_folder = Path("data/embeddings")

embedding_folder.mkdir(parents=True, exist_ok=True)


# Load embedding model
print("Loading Sentence Transformer model...")

model = SentenceTransformer("all-MiniLM-L6-v2")


# Process every chunk file
for chunk_path in chunk_folder.glob("*_chunks.json"):

    print("\nProcessing:", chunk_path.name)

    # Read chunks
    with open(chunk_path, "r", encoding="utf-8") as file:
        chunk_data = json.load(file)

    chunks = chunk_data["chunks"]

    if not chunks:
        print("No chunks found. Skipping.")
        continue

    # Extract text from every chunk
    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    # Convert text into numerical vectors
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    # Save numerical vectors
    video_id = chunk_data["video_id"]

    embedding_path = embedding_folder / f"{video_id}_embeddings.npy"

    np.save(embedding_path, embeddings)

    # Save corresponding chunk information
    metadata_path = embedding_folder / f"{video_id}_metadata.json"

    with open(metadata_path, "w", encoding="utf-8") as file:
        json.dump(
            chunks,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Total chunks:", len(chunks))
    print("Embedding shape:", embeddings.shape)
    print("Embeddings saved:", embedding_path)
    print("Metadata saved:", metadata_path)


print("\nEmbedding generation completed!")
