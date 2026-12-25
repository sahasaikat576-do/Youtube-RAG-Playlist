# 🎓 YouTube Playlist RAG Chatbot | LLM-Powered Placement Assistant

**An LLM-powered RAG application that converts particular YouTube channel DSA and DBMS lectures into an interactive placement-preparation assistant.**

Ask technical questions and receive context-aware answers retrieved from YouTube lecture transcripts, with relevant video timestamps.

## 🚀 Key Features

- **Retrieval-Augmented Generation (RAG):** Generates answers using relevant lecture content.
- **Semantic Search:** Retrieves contextually relevant lecture chunks using vector embeddings.
- **YouTube Integration:** Extracts lecture audio and metadata using `yt-dlp`.
- **Speech-to-Text:** Transcribes lecture audio using OpenAI Whisper.
- **Vector Database:** Stores and retrieves 384-dimensional embeddings using Qdrant.
- **LLM Integration:** Uses GPT-OSS 120B through Groq for contextual answer generation.
- **Video References:** Provides relevant YouTube lecture sources and timestamps.
- **API & UI:** FastAPI backend with a Streamlit frontend.

## 🛠️ Tech Stack

**Python | RAG | LLM | Groq | GPT-OSS 120B | Sentence Transformers | all-MiniLM-L6-v2 | Qdrant | Whisper | FastAPI | Streamlit | yt-dlp**

## ⚙️ Architecture

YouTube Playlists  
↓  
Audio & Metadata Extraction (yt-dlp)  
↓  
Speech-to-Text (Whisper)  
↓  
Text Chunking (500 words, 50-word overlap)  
↓  
Embeddings (all-MiniLM-L6-v2)  
↓  
Vector Storage (Qdrant)  
↓  
Semantic Retrieval  
↓  
LLM Answer Generation (GPT-OSS 120B via Groq)  
↓  
FastAPI + Streamlit

## 📊 Project Data

- **167** processed video IDs
- **1,976** chunks stored/upserted
- **384-dimensional** embeddings
- **2** subject areas: DSA and DBMS

*Counts reflect the current processing and storage run.*

## 💡 Problem It Solves

Students often need to search through lengthy technical lectures to find explanations of specific concepts. This application enables users to ask questions directly and retrieve relevant explanations from indexed DSA and DBMS lecture content.

## ▶️ Run Locally

```bash
# Clone repository
git clone YOUR_GITHUB_REPOSITORY_URL

# Enter project directory
cd YOUR_PROJECT_FOLDER

# Create virtual environment
python -m venv venv

# Activate environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start FastAPI backend
python -m uvicorn backend.main:app --reload

# Start Streamlit frontend in another terminal
python -m streamlit run frontend/app.py
```

## 🔐 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your API key or `.env` file to GitHub.

