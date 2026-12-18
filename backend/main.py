
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

import sys
from pathlib import Path

# Make the src folder accessible
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR / "src"))

from rag_pipeline import generate_answer


# Create FastAPI application
app = FastAPI(
    title="AI Engineering Playlist RAG API",
    description="Ask questions from AI Engineering lectures",
    version="1.0.0"
)


# Define the request structure
class QuestionRequest(BaseModel):
    question: str


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "AI Engineering Playlist RAG API is running!"
    }


# Question endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    try:

        if not request.question.strip():
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )

        answer = generate_answer(request.question)

        return {
            "question": request.question,
            "answer": answer
        }

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
