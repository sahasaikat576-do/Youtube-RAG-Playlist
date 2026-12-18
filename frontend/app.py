
import streamlit as st
import requests

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Aurora AI | Learning Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000/ask"


# ==================================================
# 2. CUSTOM CSS - PROFESSIONAL DARK THEME
# ==================================================

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: #101827;
    color: #F8FAFC;
}

/* Main container */
.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0B1220;
    border-right: 1px solid #263449;
}

section[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

/* Hero heading */
.hero-title {
    font-size: clamp(2.5rem, 5vw, 3.5rem);
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #F8FAFC;
    line-height: 1.2;
    margin-bottom: 12px;
}

.hero-subtitle {
    color: #A7B4C8;
    font-size: 1.05rem;
    line-height: 1.7;
    margin-bottom: 25px;
}

/* Status badge */
.status-badge {
    display: inline-block;
    padding: 7px 14px;
    border-radius: 20px;
    background: #123B35;
    border: 1px solid #247B6B;
    color: #6EE7B7;
    font-size: 0.8rem;
    margin-bottom: 20px;
}

/* Feature cards */
.feature-card {
    background: #1E293B;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    transition: all 0.25s ease;
    animation: fadeUp 0.6s ease;
}

.feature-card:hover {
    background: #26364C;
    border-color: #3B82F6;
    transform: translateY(-3px);
    box-shadow: 0 8px 22px rgba(37, 99, 235, 0.12);
}

.feature-icon {
    font-size: 1.8rem;
    margin-bottom: 10px;
}

.feature-title {
    color: #F8FAFC;
    font-weight: 700;
    font-size: 1rem;
}

.feature-description {
    color: #A7B4C8;
    font-size: 0.88rem;
    margin-top: 7px;
    line-height: 1.5;
}

/* Chat messages */
div[data-testid="stChatMessage"] {
    background: #1E293B;
    border: 1px solid #334155;
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 14px;
    animation: fadeUp 0.4s ease;
}

/* Chat message text */
div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li {
    color: #E2E8F0;
    line-height: 1.7;
}

/* Chat input */
div[data-testid="stChatInput"] {
    background: #1E293B;
    border: 1px solid #475569;
    border-radius: 14px;
}

div[data-testid="stChatInput"] textarea {
    color: #F8FAFC !important;
    caret-color: #60A5FA;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #94A3B8 !important;
}

/* Buttons */
.stButton button {
    background: #2563EB;
    color: #FFFFFF;
    border: 1px solid #3B82F6;
    border-radius: 10px;
    font-weight: 600;
    padding: 8px 14px;
    transition: all 0.2s ease;
}

.stButton button:hover {
    background: #1D4ED8;
    border-color: #60A5FA;
    color: #FFFFFF;
    transform: translateY(-2px);
}

/* Headings */
h1, h2, h3 {
    color: #F8FAFC !important;
}

/* Regular text */
p, label {
    color: #E2E8F0;
}

/* Dividers */
hr {
    border-color: #334155;
}

/* Footer */
.footer {
    text-align: center;
    color: #94A3B8;
    font-size: 0.85rem;
    margin-top: 35px;
    line-height: 1.8;
}

/* Animation */
@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(12px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: #475569;
    border-radius: 10px;
}

::-webkit-scrollbar-track {
    background: #101827;
}

/* Accessibility */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation: none !important;
        transition: none !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# ==================================================
# 4. SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:20px 5px;">

        <div style="font-size:3rem;">🤖</div>

        <h2 style="color:#60A5FA; font-weight:800;">
            AURORA AI
        </h2>

        <p style="color:#94A3B8; font-size:0.85rem;">
            Your Personal Learning Assistant
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### 🧠 About this project")

    st.write(
        "An AI-powered assistant that answers questions "
        "using your YouTube lecture transcripts."
    )

    st.divider()

    st.markdown("### ⚙️ Technology Stack")

    technologies = [
        "🎬 YouTube + yt-dlp",
        "🎙️ Whisper",
        "🔢 Sentence Transformers",
        "🗄️ Qdrant Vector Database",
        "⚡ Groq LLM",
        "🚀 FastAPI",
        "🎨 Streamlit"
    ]

    for technology in technologies:
        st.markdown(f"- {technology}")

    st.divider()

    st.markdown("### 💬 Conversation")

    if st.button("🗑️ Clear conversation", use_container_width=True):

        st.session_state.messages = []
        st.session_state.pending_question = None

        st.rerun()

    st.divider()

    st.markdown(
        "<p style='color:#64748B;font-size:0.8rem;'>"
        "Built for smarter learning."
        "</p>",
        unsafe_allow_html=True
    )


# ==================================================
# 5. HERO SECTION
# ==================================================

st.markdown(
    '<div class="status-badge">● SYSTEM READY</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-title">Your AI Learning Companion</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">'
    'Explore your lectures, ask technical questions, '
    'and understand concepts through AI-powered learning.'
    '</div>',
    unsafe_allow_html=True
)


# ==================================================
# 6. FEATURE CARDS
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div class="feature-card">

        <div class="feature-icon">🎯</div>

        <div class="feature-title">
            Context-Aware Answers
        </div>

        <div class="feature-description">
            Get answers based on relevant lecture content.
        </div>

    </div>
    """, unsafe_allow_html=True)


with col2:

    st.markdown("""
    <div class="feature-card">

        <div class="feature-icon">🔍</div>

        <div class="feature-title">
            Semantic Search
        </div>

        <div class="feature-description">
            Retrieve relevant information using vector embeddings.
        </div>

    </div>
    """, unsafe_allow_html=True)


with col3:

    st.markdown("""
    <div class="feature-card">

        <div class="feature-icon">🧠</div>

        <div class="feature-title">
            AI-Powered Learning
        </div>

        <div class="feature-description">
            Understand technical concepts through natural language.
        </div>

    </div>
    """, unsafe_allow_html=True)


st.markdown("---")


# ==================================================
# 7. SUGGESTED QUESTIONS
# ==================================================

st.markdown("### 💡 Suggested Questions")

suggested_questions = [
    "What is a linked list?",
    "Explain arrays with examples",
    "What is RAG in AI?"
]

suggestion_cols = st.columns(3)

for index, question in enumerate(suggested_questions):

    with suggestion_cols[index]:

        if st.button(
            question,
            key=f"suggestion_{index}",
            use_container_width=True
        ):

            st.session_state.pending_question = question
            st.rerun()


st.markdown("---")


# ==================================================
# 8. DISPLAY CHAT HISTORY
# ==================================================

st.markdown("### 💬 Ask Aurora AI")

for message in st.session_state.messages:

    avatar = "🧑‍💻" if message["role"] == "user" else "🤖"

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):

        st.markdown(message["content"])


# ==================================================
# 9. CHAT INPUT
# ==================================================

question = st.chat_input(
    "Ask anything from your lectures..."
)

# Use a suggested question if selected
if st.session_state.pending_question:

    question = st.session_state.pending_question

    st.session_state.pending_question = None


# ==================================================
# 10. SEND QUESTION TO FASTAPI
# ==================================================

if question:

    # Store user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Display user question
    with st.chat_message("user", avatar="🧑‍💻"):

        st.markdown(question)

    # Generate AI response
    with st.chat_message("assistant", avatar="🤖"):

        with st.spinner(
            "Searching lecture content and generating your answer..."
        ):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "question": question
                    },
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                answer = result.get(
                    "answer",
                    "No answer was returned by the API."
                )

                st.markdown(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })


            except requests.exceptions.ConnectionError:

                error_message = (
                    "Cannot connect to the FastAPI backend. "
                    "Please make sure the backend is running "
                    "on http://127.0.0.1:8000."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })


            except requests.exceptions.Timeout:

                error_message = (
                    "The request took too long. Please try again."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })


            except requests.exceptions.RequestException as error:

                error_message = f"API request failed: {error}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })


            except Exception as error:

                error_message = f"Unexpected error: {error}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })


# ==================================================
# 11. FOOTER
# ==================================================

st.markdown("""
<div class="footer">

    <div>
        Built with Python · Streamlit · FastAPI · Qdrant · Groq
    </div>

    <div style="margin-top:8px;">
        AURORA AI | Your lectures, one conversation away.
    </div>

</div>
""", unsafe_allow_html=True)


