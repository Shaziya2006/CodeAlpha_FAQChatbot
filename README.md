# NOVA – AI FAQ Chatbot

An AI-powered chatbot built with Python, Streamlit, and the Google Gemini API. NOVA provides a simple conversational interface where users can ask questions and receive AI-generated responses.

## Project Overview

NOVA is developed as part of my CodeAlpha AI Internship. The project explores conversational AI, API integration, and building an interactive chatbot using Python.

## Tech Stack

- **Python** – Core programming language
- **Streamlit** – Web application interface
- **Google Gemini API** – AI-powered response generation
- **Wikipedia API** – External knowledge retrieval module
- **JSON** – Local FAQ data storage
- **Git & GitHub** – Version control and project hosting

## Project Structure

```text
NOVA-FAQ-Chatbot/
│
├── app.py              # Streamlit application
├── chatbot.py          # Gemini chatbot integration
├── knowledge.py        # Wikipedia knowledge retrieval
├── faq_data.json       # Local FAQ dataset
├── test_chatbot.py     # Chatbot testing
├── list_models.py      # Available Gemini models
├── requirements.txt    # Project dependencies
├── .gitignore          # Excluded files
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Shaziya2006/NOVA-FAQ-Chatbot.git
cd NOVA-FAQ-Chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep this file private. Never upload it to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## Running the Application

Once started, Streamlit provides a local URL where you can interact with NOVA through your browser.

## Security

- API keys are stored outside the source code.
- `.env` and virtual environment folders are excluded through `.gitignore`.
- Streamlit Cloud uses its Secrets settings for deployment credentials.

## Future Improvements

- Integrate the local FAQ dataset into the response pipeline.
- Improve retrieval and source attribution.
- Add per-user conversation isolation.
- Implement stronger API usage controls.

## Author

Developed as part of the **CodeAlpha AI Internship**.

**Project:** NOVA – AI FAQ Chatbot

**Technologies:** Python | Streamlit | Google Gemini API