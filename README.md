# 🤖 AI & ChatGPT FAQ Chatbot

An intelligent FAQ chatbot that answers frequently asked questions about Artificial Intelligence, Machine Learning, Deep Learning, NLP, Generative AI, ChatGPT, and related concepts. Built using Python, Streamlit, and NLP techniques.

> Created and Developed by **Shashi Valluri**

---

## 📌 Project Overview

This chatbot uses **Natural Language Processing (NLP)** to understand user queries and match them with the most relevant FAQ from a curated knowledge base. It employs **TF-IDF Vectorization** and **Cosine Similarity** to find semantic matches, providing accurate and instant responses through an elegant Streamlit interface.

---

## ✨ Features

- 🧠 **30+ AI-related FAQs** across 10 categories
- 🔍 **TF-IDF + Cosine Similarity** for intelligent question matching
- 📝 **NLP Preprocessing** — lowercasing, punctuation removal, stop word filtering
- 💬 **Interactive Chat Interface** with message history
- 🎯 **Similarity Scoring** with color-coded confidence badges
- 📚 **Category Tags** for matched responses
- 💡 **Suggested Questions** for quick exploration
- 🗑️ **Clear Chat** functionality
- 📱 **Mobile-friendly** responsive layout
- 🎨 **Premium Dark UI** with glassmorphism design

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **Python 3.8+** | Core programming language |
| **Streamlit** | Web application framework |
| **Scikit-learn** | TF-IDF Vectorization & Cosine Similarity |
| **NLTK** | Text preprocessing (tokenization, stopwords) |

---

## 📂 Project Structure

```
AI_FAQ_Chatbot/
│
├── app.py              # Main Streamlit application
├── faq_data.py         # FAQ dataset and helper functions
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── assets/             # Screenshots and media
    └── .gitkeep
```

---

## 🚀 Installation Steps

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### 1. Clone the Repository

```bash
git clone https://github.com/shashivalluri/AI-ChatGPT-FAQ-Chatbot.git
cd AI-ChatGPT-FAQ-Chatbot
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## ⚙️ How It Works

```
User Question
    │
    ▼
┌──────────────────────┐
│   NLP Preprocessing   │  ← Lowercase, remove punctuation, stopwords
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  TF-IDF Vectorization │  ← Convert text to numerical vectors
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   Cosine Similarity   │  ← Compare query vector with FAQ vectors
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   Best Match Found?   │
│   (threshold ≥ 0.3)   │
└──────┬──────┬────────┘
       │      │
    Yes │      │ No
       ▼      ▼
   Return   "Sorry, I couldn't find
   Answer    a relevant answer."
```

### Step-by-Step:

1. **User Input** — The user types a question in the chat input.
2. **Text Preprocessing** — The input is cleaned: converted to lowercase, punctuation and special characters are removed, and stop words are filtered using NLTK.
3. **TF-IDF Vectorization** — Both the user query and all FAQ questions are transformed into TF-IDF vectors using Scikit-learn.
4. **Cosine Similarity** — The cosine similarity between the user query vector and each FAQ vector is computed.
5. **Response Selection** — If the highest similarity score meets the threshold (≥ 0.3), the corresponding answer is returned. Otherwise, a fallback message is displayed.

---

## 📸 Screenshots

> Add screenshots of the chatbot interface in the `assets/` folder.

| Feature | Screenshot |
|---|---|
| Main Interface | *assets/main_interface.png* |
| Chat Response | *assets/chat_response.png* |
| Sidebar Info | *assets/sidebar.png* |

---

## 🌐 Deployment Instructions

### Deploy on Streamlit Community Cloud

1. Push your code to a **GitHub repository**.
2. Go to [share.streamlit.io](https://share.streamlit.io).
3. Click **"New app"** and connect your GitHub repo.
4. Set the main file path to `app.py`.
5. Click **"Deploy"** — your app will be live in minutes!

### Deploy on Heroku

1. Add a `Procfile`:
   ```
   web: streamlit run app.py --server.port=$PORT --server.headless=true
   ```
2. Add a `setup.sh`:
   ```bash
   mkdir -p ~/.streamlit/
   echo "[server]
   headless = true
   port = \$PORT
   enableCORS = false
   " > ~/.streamlit/config.toml
   ```
3. Push to Heroku and deploy.

---

## 📊 FAQ Categories Covered

- 🧠 Artificial Intelligence
- 📈 Machine Learning
- 🔬 Deep Learning
- 🧬 Neural Networks
- 💬 Natural Language Processing
- 🎨 Generative AI
- 🤖 ChatGPT
- 📖 Large Language Models
- 👁️ Computer Vision
- 📊 Data Science

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -m 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Open a Pull Request

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- **Streamlit** — For the amazing web framework
- **Scikit-learn** — For ML utilities
- **NLTK** — For NLP tools

---

<p align="center">
  <strong>Developed by Shashi Valluri</strong><br>
  AI & ChatGPT FAQ Chatbot<br>
  Built with Python, Streamlit, NLTK & Scikit-learn
</p>
