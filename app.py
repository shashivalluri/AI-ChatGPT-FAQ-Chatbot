"""
app.py — AI & ChatGPT FAQ Chatbot
===================================
Main Streamlit application for the AI FAQ Chatbot.
Uses TF-IDF vectorization and cosine similarity to match user queries
with stored FAQ questions and return the best answer.

Built for CodeAlpha AI Internship — Task 2
"""

# ── Imports ──────────────────────────────────────────────────────────────
import re
import string

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download NLTK data quietly on first run
import nltk
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Local FAQ dataset
from faq_data import FAQ_DATA, get_questions, get_answers, get_categories


# ── NLP Preprocessing ───────────────────────────────────────────────────

def preprocess_text(text: str) -> str:
    """
    Clean and normalize text for NLP processing.

    Steps:
        1. Convert to lowercase.
        2. Remove punctuation and special characters.
        3. Remove extra whitespace.
        4. Remove English stop words.

    Args:
        text: Raw input text.

    Returns:
        Cleaned and normalized text string.
    """
    # Lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(f"[{re.escape(string.punctuation)}]", " ", text)
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    # Remove stop words
    try:
        stop_words = set(stopwords.words("english"))
        tokens = word_tokenize(text)
        text = " ".join(token for token in tokens if token not in stop_words)
    except LookupError:
        pass  # Graceful fallback if NLTK data is unavailable

    return text


# ── Similarity Matching Engine ───────────────────────────────────────────

SIMILARITY_THRESHOLD = 0.3  # Minimum similarity score to return an answer


@st.cache_resource(show_spinner=False)
def build_vectorizer():
    """
    Build and fit a TF-IDF vectorizer on the preprocessed FAQ questions.
    Cached so it only runs once per session.

    Returns:
        Tuple of (TfidfVectorizer, sparse matrix of FAQ vectors).
    """
    faq_questions = get_questions()
    preprocessed_questions = [preprocess_text(q) for q in faq_questions]

    vectorizer = TfidfVectorizer()
    faq_vectors = vectorizer.fit_transform(preprocessed_questions)

    return vectorizer, faq_vectors


def find_best_match(user_query: str) -> dict:
    """
    Find the most similar FAQ entry for a given user query.

    Args:
        user_query: The user's question.

    Returns:
        Dictionary with keys: 'question', 'answer', 'category',
        'similarity', and 'found' (bool).
    """
    vectorizer, faq_vectors = build_vectorizer()

    # Preprocess the user query
    cleaned_query = preprocess_text(user_query)

    if not cleaned_query.strip():
        return {
            "question": "",
            "answer": "Please enter a valid question.",
            "category": "",
            "similarity": 0.0,
            "found": False,
        }

    # Vectorize the user query
    query_vector = vectorizer.transform([cleaned_query])

    # Compute cosine similarity against all FAQ questions
    similarities = cosine_similarity(query_vector, faq_vectors).flatten()

    # Find the best match
    best_index = similarities.argmax()
    best_score = similarities[best_index]

    if best_score >= SIMILARITY_THRESHOLD:
        faq = FAQ_DATA[best_index]
        return {
            "question": faq["question"],
            "answer": faq["answer"],
            "category": faq["category"],
            "similarity": round(float(best_score), 4),
            "found": True,
        }
    else:
        return {
            "question": "",
            "answer": "Sorry, I couldn't find a relevant answer for that question.",
            "category": "",
            "similarity": round(float(best_score), 4),
            "found": False,
        }


# ── Streamlit Page Configuration ────────────────────────────────────────

st.set_page_config(
    page_title="AI & ChatGPT FAQ Chatbot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded",
)


# ── Custom CSS for Premium UI ────────────────────────────────────────────

st.markdown(
    """
    <style>
    /* ── Import Google Font ─────────────────────────────────────────── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ── Global Styles ──────────────────────────────────────────────── */
    html, body, [class*="st-"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #161b40 40%, #1a1a3e 70%, #24243e 100%);
    }

    /* ── Header ─────────────────────────────────────────────────────── */
    .main-header {
        text-align: center;
        padding: 2rem 1rem 1rem;
        margin-bottom: 0.5rem;
    }
    .main-header h1 {
        font-size: 2.6rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.3rem;
        letter-spacing: -0.5px;
    }
    .main-header p {
        color: #a0a8c8;
        font-size: 1.05rem;
        font-weight: 400;
        margin: 0;
    }

    /* ── Chat Container ─────────────────────────────────────────────── */
    .chat-bubble {
        padding: 1.1rem 1.4rem;
        border-radius: 16px;
        margin-bottom: 0.8rem;
        line-height: 1.65;
        font-size: 0.97rem;
        animation: fadeInUp 0.35s ease-out;
    }
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(12px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    .user-bubble {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #ffffff;
        border-bottom-right-radius: 4px;
        margin-left: 15%;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }

    .bot-bubble {
        background: rgba(255, 255, 255, 0.06);
        color: #e0e4f0;
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-bottom-left-radius: 4px;
        margin-right: 10%;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
    }

    .bot-bubble strong {
        color: #a78bfa;
    }

    /* ── Similarity Badge ───────────────────────────────────────────── */
    .sim-badge {
        display: inline-block;
        padding: 0.25rem 0.7rem;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-top: 0.5rem;
        letter-spacing: 0.3px;
    }
    .sim-high {
        background: rgba(52, 211, 153, 0.15);
        color: #34d399;
        border: 1px solid rgba(52, 211, 153, 0.3);
    }
    .sim-medium {
        background: rgba(251, 191, 36, 0.15);
        color: #fbbf24;
        border: 1px solid rgba(251, 191, 36, 0.3);
    }
    .sim-low {
        background: rgba(248, 113, 113, 0.15);
        color: #f87171;
        border: 1px solid rgba(248, 113, 113, 0.3);
    }

    /* ── Category Tag ───────────────────────────────────────────────── */
    .category-tag {
        display: inline-block;
        padding: 0.2rem 0.65rem;
        border-radius: 20px;
        font-size: 0.73rem;
        font-weight: 600;
        background: rgba(139, 92, 246, 0.15);
        color: #a78bfa;
        border: 1px solid rgba(139, 92, 246, 0.3);
        margin-bottom: 0.5rem;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }

    /* ── Info Cards ──────────────────────────────────────────────────── */
    .info-card {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 14px;
        padding: 1.2rem 1.4rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
    }
    .info-card h4 {
        color: #c4b5fd;
        font-weight: 700;
        margin-bottom: 0.6rem;
        font-size: 0.95rem;
    }
    .info-card p, .info-card li {
        color: #9ca3be;
        font-size: 0.88rem;
        line-height: 1.6;
    }

    /* ── Sidebar Styling ────────────────────────────────────────────── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #131330 0%, #1a1a3e 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.06);
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #c4b5fd !important;
    }

    /* ── Footer ─────────────────────────────────────────────────────── */
    .footer {
        text-align: center;
        padding: 2rem 1rem 1rem;
        margin-top: 2rem;
        border-top: 1px solid rgba(255, 255, 255, 0.06);
    }
    .footer p {
        color: #6b7280;
        font-size: 0.82rem;
        margin: 0.15rem 0;
    }
    .footer a {
        color: #818cf8;
        text-decoration: none;
    }

    /* ── Stats Row ──────────────────────────────────────────────────── */
    .stats-row {
        display: flex;
        gap: 0.8rem;
        margin-bottom: 1.2rem;
    }
    .stat-card {
        flex: 1;
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
    }
    .stat-card .stat-number {
        font-size: 1.7rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .stat-card .stat-label {
        color: #8891b0;
        font-size: 0.78rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-top: 0.25rem;
    }

    /* ── Streamlit Element Overrides ─────────────────────────────────── */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.06) !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        border-radius: 12px !important;
        color: #e0e4f0 !important;
        padding: 0.75rem 1rem !important;
        font-size: 1rem !important;
        font-family: 'Inter', sans-serif !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }
    .stTextInput > div > div > input:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.2) !important;
    }
    .stTextInput > div > div > input::placeholder {
        color: #6b7280 !important;
    }

    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.65rem 2rem !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        font-family: 'Inter', sans-serif !important;
        letter-spacing: 0.3px;
        transition: transform 0.15s ease, box-shadow 0.15s ease !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 25px rgba(102, 126, 234, 0.45) !important;
    }
    .stButton > button:active {
        transform: translateY(0) !important;
    }

    /* ── Divider ────────────────────────────────────────────────────── */
    hr {
        border: none;
        border-top: 1px solid rgba(255, 255, 255, 0.06);
        margin: 1.5rem 0;
    }

    /* ── Hide Streamlit Defaults ────────────────────────────────────── */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}

    /* ── Empty Chat State ───────────────────────────────────────────── */
    .empty-state {
        text-align: center;
        padding: 3rem 1rem;
        color: #6b7280;
    }
    .empty-state .emoji {
        font-size: 3.5rem;
        margin-bottom: 1rem;
        display: block;
    }
    .empty-state p {
        font-size: 1rem;
        color: #8891b0;
        max-width: 400px;
        margin: 0 auto;
        line-height: 1.6;
    }

    /* ── Suggested Questions ─────────────────────────────────────────── */
    .suggestion-chip {
        display: inline-block;
        padding: 0.45rem 1rem;
        border-radius: 20px;
        font-size: 0.82rem;
        font-weight: 500;
        background: rgba(102, 126, 234, 0.1);
        color: #818cf8;
        border: 1px solid rgba(102, 126, 234, 0.2);
        margin: 0.3rem;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ── Session State Initialization ─────────────────────────────────────────

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "query_count" not in st.session_state:
    st.session_state.query_count = 0


# ── Sidebar ──────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("## 🤖 About This Project")

    st.markdown(
        """
        <div class="info-card">
            <h4>📌 Project Info</h4>
            <p>
                <strong>Name:</strong> AI & ChatGPT FAQ Chatbot<br>
                <strong>Task:</strong> CodeAlpha AI Internship — Task 2<br>
                <strong>Type:</strong> NLP-based FAQ Chatbot
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="info-card">
            <h4>🛠️ Tech Stack</h4>
            <p>
                • Python &nbsp;·&nbsp; Streamlit<br>
                • Scikit-learn (TF-IDF)<br>
                • NLTK (Preprocessing)<br>
                • Cosine Similarity
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="info-card">
            <h4>💡 How It Works</h4>
            <p>
                1. Your question is cleaned & preprocessed<br>
                2. TF-IDF converts text to numerical vectors<br>
                3. Cosine similarity finds the closest FAQ<br>
                4. The best matching answer is returned
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── FAQ Category Browser ──
    st.markdown("---")
    st.markdown("### 📚 FAQ Categories")

    categories = get_categories()
    for cat in categories:
        count = sum(1 for faq in FAQ_DATA if faq["category"] == cat)
        st.markdown(f"• **{cat}** ({count})")

    # ── Clear Chat Button ──
    st.markdown("---")
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.query_count = 0
        st.rerun()


# ── Main Header ──────────────────────────────────────────────────────────

st.markdown(
    """
    <div class="main-header">
        <h1>🤖 AI & ChatGPT FAQ Chatbot</h1>
        <p>Ask me anything about AI, Machine Learning, Deep Learning, NLP, and more!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Stats Row ────────────────────────────────────────────────────────────

total_faqs = len(FAQ_DATA)
total_categories = len(categories)
total_queries = st.session_state.query_count

st.markdown(
    f"""
    <div class="stats-row">
        <div class="stat-card">
            <div class="stat-number">{total_faqs}</div>
            <div class="stat-label">FAQs</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">{total_categories}</div>
            <div class="stat-label">Categories</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">{total_queries}</div>
            <div class="stat-label">Queries</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ── User Input Section ──────────────────────────────────────────────────

user_input = st.text_input(
    "💬 Type your AI question here",
    placeholder="e.g., What is Deep Learning?",
    label_visibility="collapsed",
    key="user_question_input",
)

# ── Action Buttons ───────────────────────────────────────────────────────

col1, col2, col3 = st.columns([1, 1, 1])

with col2:
    ask_button = st.button("🚀 Ask", use_container_width=True)

# ── Process Query ────────────────────────────────────────────────────────

if ask_button and user_input.strip():
    # Increment query counter
    st.session_state.query_count += 1

    # Find the best matching FAQ
    result = find_best_match(user_input)

    # Store in chat history
    st.session_state.chat_history.append(
        {"role": "user", "content": user_input}
    )
    st.session_state.chat_history.append(
        {
            "role": "bot",
            "content": result["answer"],
            "category": result["category"],
            "similarity": result["similarity"],
            "matched_question": result["question"],
            "found": result["found"],
        }
    )
    st.rerun()

elif ask_button and not user_input.strip():
    st.warning("⚠️ Please enter a question before clicking Ask.")

# ── Suggested Questions (shown when chat is empty) ──────────────────────

if not st.session_state.chat_history:
    st.markdown(
        """
        <div class="empty-state">
            <span class="emoji">💬</span>
            <p>Start a conversation by typing your question above, or try one of the suggested topics below.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    suggestions = [
        "What is Artificial Intelligence?",
        "How does ChatGPT work?",
        "What is Deep Learning?",
        "Explain TF-IDF",
        "What are GANs?",
        "What is NLP?",
    ]

    suggestion_cols = st.columns(3)
    for i, suggestion in enumerate(suggestions):
        with suggestion_cols[i % 3]:
            if st.button(suggestion, key=f"sug_{i}", use_container_width=True):
                # Process the suggestion
                st.session_state.query_count += 1
                result = find_best_match(suggestion)
                st.session_state.chat_history.append(
                    {"role": "user", "content": suggestion}
                )
                st.session_state.chat_history.append(
                    {
                        "role": "bot",
                        "content": result["answer"],
                        "category": result["category"],
                        "similarity": result["similarity"],
                        "matched_question": result["question"],
                        "found": result["found"],
                    }
                )
                st.rerun()

# ── Chat History Display ────────────────────────────────────────────────

if st.session_state.chat_history:
    st.markdown("### 💬 Chat History")

    for message in st.session_state.chat_history:
        if message["role"] == "user":
            st.markdown(
                f'<div class="chat-bubble user-bubble">🧑 &nbsp; {message["content"]}</div>',
                unsafe_allow_html=True,
            )
        else:
            # Build bot response HTML
            bot_html = '<div class="chat-bubble bot-bubble">'

            # Category tag
            if message.get("category"):
                bot_html += (
                    f'<span class="category-tag">{message["category"]}</span><br>'
                )

            # Matched question
            if message.get("found") and message.get("matched_question"):
                bot_html += (
                    f'<strong>📌 Matched:</strong> {message["matched_question"]}<br><br>'
                )

            # Answer text
            bot_html += f'🤖 &nbsp; {message["content"]}'

            # Similarity badge
            sim = message.get("similarity", 0)
            if sim >= 0.6:
                badge_class = "sim-high"
                badge_icon = "✅"
            elif sim >= SIMILARITY_THRESHOLD:
                badge_class = "sim-medium"
                badge_icon = "🟡"
            else:
                badge_class = "sim-low"
                badge_icon = "🔴"

            bot_html += (
                f'<br><span class="sim-badge {badge_class}">'
                f"{badge_icon} Similarity: {sim:.1%}</span>"
            )

            bot_html += "</div>"

            st.markdown(bot_html, unsafe_allow_html=True)


# ── Footer ───────────────────────────────────────────────────────────────

st.markdown("---")
st.markdown(
    """
    <div class="footer">
        <p><strong>Built for CodeAlpha AI Internship — Task 2</strong></p>
        <p>Powered by Python · Streamlit · Scikit-learn · NLTK</p>
        <p>© 2026 AI & ChatGPT FAQ Chatbot</p>
    </div>
    """,
    unsafe_allow_html=True,
)
