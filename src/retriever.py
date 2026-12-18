
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Connect to existing Qdrant database
client = QdrantClient(path="qdrant_db")


COLLECTION_NAME = "youtube_lecture_chunks"


def retrieve_chunks(question, top_k=3):

    # Convert user question into embedding
    query_embedding = model.encode(
        question,
        normalize_embeddings=True
    ).tolist()

    # Search Qdrant
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        limit=top_k,
        with_payload=True
    ).points

    # Display retrieved results
    for index, point in enumerate(results, start=1):

        payload = point.payload

        print("\nResult:", index)
        print("Similarity score:", point.score)
        print("Video title:", payload["title"])
        print("Start time:", payload["start_time"])
        print("End time:", payload["end_time"])
        print("Text:", payload["text"])

    return results


if __name__ == "__main__":

    question = input("\nAsk a question about your playlist: ")

    retrieve_chunks(question)

    client.close()
