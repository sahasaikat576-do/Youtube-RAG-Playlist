
import json
import uuid
import numpy as np

from pathlib import Path
from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
    Filter,
    FieldCondition,
    MatchAny
)


# -----------------------------------
# CONFIGURATION
# -----------------------------------

EMBEDDING_FOLDER = Path("data/embeddings")
DB_PATH = "qdrant_db"
COLLECTION_NAME = "youtube_lecture_chunks"

client = QdrantClient(path=DB_PATH)


# -----------------------------------
# MAIN VECTOR STORE FUNCTION
# -----------------------------------

def create_vector_database():

    if not EMBEDDING_FOLDER.exists():
        raise FileNotFoundError(
            f"Embedding folder not found: {EMBEDDING_FOLDER}"
        )

    embedding_files = sorted(
        EMBEDDING_FOLDER.glob("*_embeddings.npy")
    )

    if not embedding_files:
        raise ValueError(
            "No embedding files found. Generate embeddings first."
        )

    all_points = []
    all_video_ids = []
    vector_dimension = None

    # -----------------------------------
    # LOAD ALL CURRENT EMBEDDINGS
    # -----------------------------------

    for embedding_path in embedding_files:

        print("\nProcessing:", embedding_path.name)

        video_id = embedding_path.name.replace(
            "_embeddings.npy", ""
        )

        metadata_path = (
            EMBEDDING_FOLDER / f"{video_id}_metadata.json"
        )

        if not metadata_path.exists():
            raise FileNotFoundError(
                f"Metadata missing for video: {video_id}"
            )

        embeddings = np.load(embedding_path)

        with open(metadata_path, "r", encoding="utf-8") as file:
            chunks = json.load(file)

        if len(embeddings) != len(chunks):
            raise ValueError(
                f"Embedding/chunk mismatch for {video_id}"
            )

        if len(chunks) == 0:
            print("No chunks. Skipping.")
            continue

        if embeddings.ndim != 2:
            raise ValueError(
                f"Invalid embedding shape: {embeddings.shape}"
            )

        if vector_dimension is None:
            vector_dimension = embeddings.shape[1]

        elif embeddings.shape[1] != vector_dimension:
            raise ValueError(
                "Embedding dimensions are inconsistent."
            )

        all_video_ids.append(video_id)

        # -----------------------------------
        # CREATE QDRANT POINTS
        # -----------------------------------

        for chunk, embedding in zip(chunks, embeddings):

            point_id = str(
                uuid.uuid5(
                    uuid.NAMESPACE_URL,
                    chunk["chunk_id"]
                )
            )

            point = PointStruct(
                id=point_id,
                vector=embedding.tolist(),
                payload={
                    "chunk_id": chunk["chunk_id"],
                    "video_id": chunk["video_id"],
                    "title": chunk["title"],
                    "start_time": float(chunk["start_time"]),
                    "end_time": float(chunk["end_time"]),
                    "text": chunk["text"]
                }
            )

            all_points.append(point)

    if not all_points:
        raise ValueError(
            "No valid chunks found. Existing database was not changed."
        )

    # -----------------------------------
    # CREATE COLLECTION IF NECESSARY
    # -----------------------------------

    if not client.collection_exists(COLLECTION_NAME):

        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=vector_dimension,
                distance=Distance.COSINE
            )
        )

        print("\nQdrant collection created!")

    else:

        collection_info = client.get_collection(
            COLLECTION_NAME
        )

        existing_dimension = (
            collection_info.config.params.vectors.size
        )

        if existing_dimension != vector_dimension:
            raise ValueError(
                "Embedding dimension mismatch. "
                f"Existing: {existing_dimension}, "
                f"New: {vector_dimension}. "
                "Use the same embedding model or rebuild the collection."
            )

    # -----------------------------------
    # REMOVE OLD VIDEO RECORDS
    # -----------------------------------

    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=Filter(
            must_not=[
                FieldCondition(
                    key="video_id",
                    match=MatchAny(any=all_video_ids)
                )
            ]
        ),
        wait=True
    )

    print("\nOld video records removed where necessary.")

    # -----------------------------------
    # UPSERT CURRENT POINTS
    # -----------------------------------

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=all_points,
        wait=True
    )

    print("\nStored chunks:", len(all_points))

    # -----------------------------------
    # DISPLAY DATABASE INFORMATION
    # -----------------------------------

    collection_info = client.get_collection(
        COLLECTION_NAME
    )

    print(
        "\nTotal records in Qdrant:",
        collection_info.points_count
    )

    print("\nVideo IDs processed:", len(all_video_ids))

    print("\nQdrant database updated successfully!")


# -----------------------------------
# EXECUTION
# -----------------------------------

if __name__ == "__main__":

    try:
        create_vector_database()

    finally:
        client.close()

