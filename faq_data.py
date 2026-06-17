"""
faq_data.py — AI & ChatGPT FAQ Dataset
=======================================
Contains a comprehensive list of frequently asked questions and answers
covering Artificial Intelligence, Machine Learning, Deep Learning, NLP,
Generative AI, ChatGPT, and related topics.

Each FAQ entry is a dictionary with 'question', 'answer', and 'category' keys.
"""

FAQ_DATA = [
    # ── Artificial Intelligence ──────────────────────────────────────────
    {
        "question": "What is Artificial Intelligence?",
        "answer": (
            "Artificial Intelligence (AI) is the simulation of human intelligence "
            "by machines. It enables computers to perform tasks such as learning, "
            "reasoning, problem-solving, perception, and language understanding that "
            "typically require human intelligence."
        ),
        "category": "Artificial Intelligence",
    },
    {
        "question": "What are the types of Artificial Intelligence?",
        "answer": (
            "AI is broadly classified into three types:\n"
            "1. **Narrow AI (Weak AI)** — designed for a specific task (e.g., voice assistants).\n"
            "2. **General AI (Strong AI)** — hypothetical AI with human-level understanding.\n"
            "3. **Super AI** — a theoretical concept where AI surpasses human intelligence."
        ),
        "category": "Artificial Intelligence",
    },
    {
        "question": "What are some real-world applications of AI?",
        "answer": (
            "AI is used in healthcare (diagnostics, drug discovery), finance (fraud detection, "
            "algorithmic trading), autonomous vehicles, virtual assistants (Siri, Alexa), "
            "recommendation systems (Netflix, Spotify), robotics, cybersecurity, and more."
        ),
        "category": "Artificial Intelligence",
    },

    # ── Machine Learning ─────────────────────────────────────────────────
    {
        "question": "What is Machine Learning?",
        "answer": (
            "Machine Learning (ML) is a subset of AI that enables systems to learn from data "
            "and improve their performance over time without being explicitly programmed. "
            "It uses statistical techniques to identify patterns in data."
        ),
        "category": "Machine Learning",
    },
    {
        "question": "What are the types of Machine Learning?",
        "answer": (
            "There are three main types:\n"
            "1. **Supervised Learning** — the model learns from labeled data (e.g., classification, regression).\n"
            "2. **Unsupervised Learning** — the model finds patterns in unlabeled data (e.g., clustering).\n"
            "3. **Reinforcement Learning** — the agent learns by interacting with an environment and "
            "receiving rewards or penalties."
        ),
        "category": "Machine Learning",
    },
    {
        "question": "What is the difference between AI and Machine Learning?",
        "answer": (
            "AI is the broader concept of machines simulating human intelligence. "
            "Machine Learning is a subset of AI that focuses specifically on learning "
            "from data. In short, all ML is AI, but not all AI is ML."
        ),
        "category": "Machine Learning",
    },
    {
        "question": "What is overfitting in Machine Learning?",
        "answer": (
            "Overfitting occurs when a model learns the training data too well, including "
            "noise and outliers, and performs poorly on unseen data. Techniques like "
            "cross-validation, regularization, pruning, and dropout help prevent overfitting."
        ),
        "category": "Machine Learning",
    },

    # ── Deep Learning ────────────────────────────────────────────────────
    {
        "question": "What is Deep Learning?",
        "answer": (
            "Deep Learning is a subset of Machine Learning that uses artificial neural "
            "networks with multiple layers (deep networks) to model complex patterns "
            "in large amounts of data. It powers applications like image recognition, "
            "speech recognition, and natural language processing."
        ),
        "category": "Deep Learning",
    },
    {
        "question": "What is the difference between Machine Learning and Deep Learning?",
        "answer": (
            "Machine Learning uses algorithms that learn from structured data and often "
            "requires manual feature engineering. Deep Learning uses multi-layered neural "
            "networks that automatically learn features from raw data, making it more "
            "suitable for unstructured data like images, audio, and text."
        ),
        "category": "Deep Learning",
    },
    {
        "question": "What are Convolutional Neural Networks?",
        "answer": (
            "Convolutional Neural Networks (CNNs) are a class of deep neural networks "
            "primarily used for analyzing visual data. They use convolutional layers to "
            "automatically detect spatial features like edges, textures, and patterns, "
            "making them ideal for image classification, object detection, and video analysis."
        ),
        "category": "Deep Learning",
    },

    # ── Neural Networks ──────────────────────────────────────────────────
    {
        "question": "What is a Neural Network?",
        "answer": (
            "A Neural Network is a computational model inspired by the structure of the "
            "human brain. It consists of interconnected nodes (neurons) organized in layers: "
            "an input layer, one or more hidden layers, and an output layer. Each connection "
            "has a weight that is adjusted during training."
        ),
        "category": "Neural Networks",
    },
    {
        "question": "What is an activation function in neural networks?",
        "answer": (
            "An activation function determines whether a neuron should be activated. "
            "Common activation functions include:\n"
            "- **ReLU (Rectified Linear Unit)** — outputs the input if positive, else zero.\n"
            "- **Sigmoid** — maps values between 0 and 1.\n"
            "- **Tanh** — maps values between -1 and 1.\n"
            "- **Softmax** — used in the output layer for multi-class classification."
        ),
        "category": "Neural Networks",
    },
    {
        "question": "What is backpropagation?",
        "answer": (
            "Backpropagation is an algorithm used to train neural networks. It calculates "
            "the gradient of the loss function with respect to each weight by propagating "
            "the error backward through the network, then updates the weights to minimize "
            "the loss using gradient descent."
        ),
        "category": "Neural Networks",
    },

    # ── Natural Language Processing ──────────────────────────────────────
    {
        "question": "What is Natural Language Processing?",
        "answer": (
            "Natural Language Processing (NLP) is a branch of AI that enables computers "
            "to understand, interpret, and generate human language. Applications include "
            "machine translation, sentiment analysis, chatbots, text summarization, and "
            "speech recognition."
        ),
        "category": "Natural Language Processing",
    },
    {
        "question": "What is tokenization in NLP?",
        "answer": (
            "Tokenization is the process of breaking text into smaller units called tokens. "
            "These tokens can be words, subwords, or characters. It is a fundamental "
            "preprocessing step in NLP that helps models understand and process text data."
        ),
        "category": "Natural Language Processing",
    },
    {
        "question": "What is TF-IDF?",
        "answer": (
            "TF-IDF (Term Frequency–Inverse Document Frequency) is a numerical statistic "
            "that reflects how important a word is to a document in a collection. TF measures "
            "how frequently a term appears in a document, while IDF measures how unique the "
            "term is across all documents. It is widely used in information retrieval and "
            "text mining."
        ),
        "category": "Natural Language Processing",
    },
    {
        "question": "What is sentiment analysis?",
        "answer": (
            "Sentiment analysis is an NLP technique used to determine the emotional tone "
            "behind a piece of text — whether it is positive, negative, or neutral. It is "
            "commonly used in social media monitoring, customer feedback analysis, and "
            "brand reputation management."
        ),
        "category": "Natural Language Processing",
    },

    # ── Generative AI ────────────────────────────────────────────────────
    {
        "question": "What is Generative AI?",
        "answer": (
            "Generative AI refers to AI systems that can create new content — text, images, "
            "music, code, and more — by learning patterns from existing data. Examples include "
            "ChatGPT for text, DALL·E for images, and GitHub Copilot for code generation."
        ),
        "category": "Generative AI",
    },
    {
        "question": "What are GANs?",
        "answer": (
            "Generative Adversarial Networks (GANs) consist of two neural networks — a "
            "Generator and a Discriminator — that compete against each other. The generator "
            "creates fake data, and the discriminator tries to distinguish it from real data. "
            "Through this adversarial process, the generator learns to produce highly realistic outputs."
        ),
        "category": "Generative AI",
    },
    {
        "question": "What is a diffusion model?",
        "answer": (
            "Diffusion models are a class of generative models that learn to create data by "
            "reversing a gradual noising process. They start from random noise and iteratively "
            "denoise it to produce high-quality images. Models like Stable Diffusion and "
            "DALL·E 2 are based on this approach."
        ),
        "category": "Generative AI",
    },

    # ── ChatGPT & Large Language Models ──────────────────────────────────
    {
        "question": "What is ChatGPT?",
        "answer": (
            "ChatGPT is an AI chatbot developed by OpenAI based on the GPT (Generative "
            "Pre-trained Transformer) architecture. It can understand and generate human-like "
            "text, answer questions, write code, create content, and assist with a wide range "
            "of tasks through natural conversation."
        ),
        "category": "ChatGPT",
    },
    {
        "question": "How does ChatGPT work?",
        "answer": (
            "ChatGPT works by using a large language model trained on vast amounts of text data. "
            "It uses the Transformer architecture with self-attention mechanisms to understand "
            "context and generate coherent responses. It was further fine-tuned using Reinforcement "
            "Learning from Human Feedback (RLHF) to produce helpful and safe outputs."
        ),
        "category": "ChatGPT",
    },
    {
        "question": "What is a Large Language Model?",
        "answer": (
            "A Large Language Model (LLM) is a deep learning model trained on massive text "
            "datasets to understand and generate human language. LLMs like GPT-4, Gemini, "
            "Claude, and LLaMA use billions of parameters and the Transformer architecture "
            "to perform tasks like text generation, translation, summarization, and reasoning."
        ),
        "category": "Large Language Models",
    },
    {
        "question": "What is the Transformer architecture?",
        "answer": (
            "The Transformer is a neural network architecture introduced in the paper "
            "'Attention is All You Need' (2017). It relies entirely on self-attention "
            "mechanisms to capture relationships between all elements in a sequence, "
            "enabling parallel processing. It is the foundation of models like BERT, GPT, "
            "and T5."
        ),
        "category": "Large Language Models",
    },
    {
        "question": "What is prompt engineering?",
        "answer": (
            "Prompt engineering is the practice of designing and optimizing input prompts "
            "to get the best possible output from AI language models. Techniques include "
            "zero-shot prompting, few-shot prompting, chain-of-thought prompting, and "
            "providing clear context and instructions."
        ),
        "category": "Large Language Models",
    },

    # ── Computer Vision ──────────────────────────────────────────────────
    {
        "question": "What is Computer Vision?",
        "answer": (
            "Computer Vision is a field of AI that enables computers to interpret and "
            "understand visual information from the world — images and videos. Applications "
            "include facial recognition, autonomous driving, medical imaging, object detection, "
            "and augmented reality."
        ),
        "category": "Computer Vision",
    },
    {
        "question": "What is object detection?",
        "answer": (
            "Object detection is a computer vision technique that identifies and locates "
            "objects within an image or video frame. Popular algorithms include YOLO "
            "(You Only Look Once), SSD (Single Shot Detector), and Faster R-CNN. It is "
            "widely used in autonomous vehicles, surveillance, and retail analytics."
        ),
        "category": "Computer Vision",
    },

    # ── Data Science ─────────────────────────────────────────────────────
    {
        "question": "What is Data Science?",
        "answer": (
            "Data Science is an interdisciplinary field that uses statistics, programming, "
            "and domain expertise to extract meaningful insights from structured and "
            "unstructured data. It encompasses data collection, cleaning, analysis, "
            "visualization, and building predictive models."
        ),
        "category": "Data Science",
    },
    {
        "question": "What is the difference between Data Science and Machine Learning?",
        "answer": (
            "Data Science is a broad field that includes data collection, analysis, "
            "visualization, and deriving insights. Machine Learning is a subset of Data "
            "Science focused specifically on building models that learn from data. A data "
            "scientist may use ML as one of many tools in their workflow."
        ),
        "category": "Data Science",
    },
    {
        "question": "What is feature engineering?",
        "answer": (
            "Feature engineering is the process of selecting, transforming, and creating "
            "input variables (features) from raw data to improve the performance of machine "
            "learning models. Good feature engineering can significantly boost model accuracy "
            "and is often considered more impactful than choosing a complex algorithm."
        ),
        "category": "Data Science",
    },
]


def get_questions():
    """Return a list of all FAQ questions."""
    return [faq["question"] for faq in FAQ_DATA]


def get_answers():
    """Return a list of all FAQ answers."""
    return [faq["answer"] for faq in FAQ_DATA]


def get_categories():
    """Return a sorted list of unique FAQ categories."""
    return sorted(set(faq["category"] for faq in FAQ_DATA))


def get_faq_by_category(category):
    """Return all FAQs belonging to a specific category."""
    return [faq for faq in FAQ_DATA if faq["category"] == category]
