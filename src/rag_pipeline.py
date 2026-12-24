import os

from dotenv import load_dotenv
from groq import Groq

from retriever import retrieve_chunks


# -----------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# -----------------------------------------

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")


# -----------------------------------------
# 2. INITIALIZE GROQ CLIENT
# -----------------------------------------

client = Groq(api_key=my_api_key)

groqmodel = "openai/gpt-oss-120b"


# -----------------------------------------
# 3. FORMAT TIMESTAMP
# -----------------------------------------

def format_timestamp(seconds):

    seconds = int(seconds)

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    remaining_seconds = seconds % 60

    return f"{hours:02d}:{minutes:02d}:{remaining_seconds:02d}"


# -----------------------------------------
# 4. GENERATE RAG ANSWER
# -----------------------------------------

def generate_answer(question):

    # Step 1: Retrieve relevant lecture chunks
    results = retrieve_chunks(question, top_k=3)

    if not results:
        return "No relevant lecture content was found."

    # Step 2: Construct context
    context = ""

    sources = []

    for index, point in enumerate(results, start=1):

        payload = point.payload

        title = payload.get("title", "Unknown Video")
        video_id = payload.get("video_id", "")
        start_time = payload.get("start_time", 0)
        end_time = payload.get("end_time", 0)
        text = payload.get("text", "")

        start_timestamp = format_timestamp(start_time)
        end_timestamp = format_timestamp(end_time)

        # Create video URL
        video_url = ""

        if video_id:
            video_url = (
                f"https://www.youtube.com/watch?v={video_id}"
                f"&t={int(start_time)}s"
            )

        # Display retrieved source information
        print(f"\nRetrieved Source {index}")
        print("Title:", title)
        print("Video ID:", video_id)
        print("Video URL:", video_url)

        # Store source separately
        sources.append({
            "title": title,
            "timestamp": start_timestamp,
            "url": video_url
        })

        # Construct context for LLM
        context += f"""
Source {index}

Video Title: {title}

Timestamp: {start_timestamp} - {end_timestamp}

Lecture Content: {text}

"""

    # Step 3: System instructions
    system_message = {
        "role": "system",
        "content": """
You are an AI teaching assistant.

Answer the student's question using the provided
lecture context.

Instructions:

1. Use the retrieved lecture content as your primary source.
2. Explain concepts in simple and clear language.
3. Do not invent information that is not supported
   by the lecture context.
4. If the context does not contain the answer,
   clearly say that the lecture does not provide
   enough information.
5. Do not generate YouTube URLs yourself.
6. Do not mention unrelated playlists or instructors.
7. Do not invent video titles or source references.
8. Keep the answer relevant to the student's question.
"""
    }

    # Step 4: Prepare user message
    user_message = {
        "role": "user",
        "content": f"""
Student Question:

{question}

Retrieved Lecture Context:

{context}

Answer the student's question based on this context.
"""
    }

    messages = [system_message, user_message]

    # Step 5: Generate answer using Groq
    response = client.chat.completions.create(
        model=groqmodel,
        messages=messages
    )

    answer = response.choices[0].message.content

    # Step 6: Attach actual retrieved sources
    source_section = "\n\n### 📚 Relevant Lecture Sources\n"

    for index, source in enumerate(sources, start=1):

        source_section += (
            f"\n{index}. **{source['title']}**\n"
            f"   - Timestamp: {source['timestamp']}\n"
        )

        if source["url"]:
            source_section += (
                f"   - [Watch lecture]({source['url']})\n"
            )

    return answer + source_section


# -----------------------------------------
# 5. TEST THE RAG PIPELINE
# -----------------------------------------

if __name__ == "__main__":

    question = input("\nAsk a question: ")

    answer = generate_answer(question)

    print("\nAI ASSISTANT ANSWER")
    print("-------------------")
    print(answer)
