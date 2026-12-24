
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer


# -----------------------------------
# CONFIGURATION
# -----------------------------------

DB_PATH = "qdrant_db"
COLLECTION_NAME = "youtube_lecture_chunks"

# Connect to existing Qdrant database
client = QdrantClient(path=DB_PATH)

# Load embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")


# -----------------------------------
# CHECK QDRANT DATABASE
# -----------------------------------

def check_database():

    print("\n========== DATABASE INFORMATION ==========")

    info = client.get_collection(COLLECTION_NAME)

    print("Collection status:", info.status)
    print("Vector configuration:", info.config.params.vectors)
    print("Points count:", info.points_count)

    # Retrieve one sample record with its vector
    sample, next_offset = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=1,
        with_payload=True,
        with_vectors=True
    )

    if sample:

        print("\n========== SAMPLE STORED RECORD ==========")

        print("Payload:", sample[0].payload)

        vector = sample[0].vector

        print("\nStored vector information:")
        print("Vector type:", type(vector))
        print("Vector dimension:", len(vector))
        print("First 5 values:", vector[:5])

    else:
        print("\nNo records found in Qdrant!")


# -----------------------------------
# RETRIEVE RELEVANT CHUNKS
# -----------------------------------

def retrieve_chunks(question, top_k=3):

    print("\n========== SEARCHING QDRANT ==========")

    # Convert user question into embedding
    query_embedding = model.encode(
        question,
        normalize_embeddings=True
    ).tolist()

    print("Query embedding dimension:", len(query_embedding))

    # Search Qdrant
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        limit=top_k,
        with_payload=True
    ).points

    print("\nNumber of results found:", len(results))

    # Display retrieved results
    for index, point in enumerate(results, start=1):

        payload = point.payload

        print("\nResult:", index)
        print("Similarity score:", point.score)
        print("Video title:", payload.get("title"))
        print("Video ID:", payload.get("video_id"))
        print("Start time:", payload.get("start_time"))
        print("End time:", payload.get("end_time"))
        print("Text:", payload.get("text"))

    return results


# -----------------------------------
# MAIN EXECUTION
# -----------------------------------

if __name__ == "__main__":

    try:

        # First inspect database
        check_database()

        # Ask user question
        question = input(
            "\nAsk a question about your playlist: "
        )

        # Retrieve relevant chunks
        retrieve_chunks(question)

    except Exception as error:

        print("\nAn error occurred:")
        print(error)

    finally:

        client.close()
        print("\nQdrant connection closed.")

