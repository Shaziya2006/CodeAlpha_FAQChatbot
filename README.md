# NOVA – AI-Powered FAQ Chatbot

NOVA is an intelligent FAQ chatbot.

It uses Natural Language Processing (NLP) to identify user questions and retrieve relevant answers from a locally maintained FAQ dataset. When no suitable FAQ match is found, NOVA uses Google Gemini to generate a response.

## Features

- Interactive chatbot interface built with Streamlit.
- Custom FAQ dataset stored in JSON format.
- Text preprocessing using NLTK.
- Tokenization, stopword removal and lemmatization.
- TF-IDF vectorization for converting text into numerical features.
- Cosine similarity for matching user questions with stored FAQs.
- Similarity threshold and word-overlap checks to reject unrelated questions.
- Google Gemini integration for answering questions outside the FAQ dataset.
- Conversation history within the chat session.

## Technology Stack

- Python
- Streamlit
- NLTK
- Scikit-learn
- Google Gemini API
- JSON
- Git and GitHub

## How It Works

NOVA follows a hybrid approach:

1. The user enters a question through the Streamlit interface.
2. The question is cleaned and preprocessed using NLP techniques.
3. TF-IDF converts the question into numerical features.
4. Cosine similarity compares it with questions in the FAQ dataset.
5. If a sufficiently relevant match is found, NOVA displays the stored FAQ answer.
6. If no suitable match is found, the question is passed to Google Gemini for a generated response.

## Project Structure

```text
CodeAlpha_FAQChatbot/
│
├── app.py
├── chatbot.py
├── faq_matcher.py
├── faq_data.json
├── knowledge.py
├── test_chatbot.py
├── test_faq_matcher.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Shaziya2006/CodeAlpha_FAQChatbot.git
```

2. Navigate into the project directory:

```bash
cd CodeAlpha_FAQChatbot
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

6. Run the application:

```bash
streamlit run app.py
```

## Learning Outcomes

- Understanding NLP preprocessing techniques.
- Implementing TF-IDF and cosine similarity.
- Building an FAQ retrieval system.
- Integrating a generative AI model with a traditional NLP system.
- Developing interactive applications using Streamlit.
- Managing and deploying projects using GitHub and Streamlit Community Cloud.

## Developer

Developed as part of the CodeAlpha AI Internship.
