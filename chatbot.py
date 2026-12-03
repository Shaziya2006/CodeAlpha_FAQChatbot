import time
import os
import streamlit as st

from dotenv import load_dotenv
from google import genai
from google.genai import types

# =====================================================
# LOAD ENVIRONMENT VARIABLES
# =====================================================

# Load .env file for localhost
load_dotenv()

# =====================================================
# GEMINI API KEY CONFIGURATION
# =====================================================

# First, try to get the API key from Streamlit Cloud Secrets
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]

except (KeyError, FileNotFoundError):

    # If Streamlit Secrets is unavailable, use local .env
    API_KEY = os.getenv("GEMINI_API_KEY")

# Check if API key exists
if not API_KEY:
    raise ValueError(
        "Gemini API key not found. "
        "Please configure GEMINI_API_KEY in Streamlit Cloud Secrets "
        "or your local .env file."
    )

# =====================================================
# CONNECT TO GEMINI
# =====================================================

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"

# =====================================================
# SYSTEM INSTRUCTION
# =====================================================

SYSTEM_INSTRUCTION = """
You are an intelligent, friendly, all-in-one AI assistant.

Your responsibilities:
1. Answer questions from different subjects.
2. Understand casual language and common spelling mistakes.
3. Give relevant, clear and accurate explanations.
4. Use simple examples when explaining difficult concepts.
5. Remember the conversation context when answering follow-up questions.
6. Never invent facts or sources.
7. If you are unsure, clearly admit it.
8. Organize answers so they are easy to understand.
"""

# =====================================================
# CREATE GEMINI CHAT
# =====================================================

chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        temperature=0.3,
        max_output_tokens=600
    )
)

# =====================================================
# GET AI RESPONSE
# =====================================================

def get_ai_response(question):

    for attempt in range(3):

        try:

            response = chat.send_message(question)

            return response.text

        except Exception as error:

            error_code = getattr(error, "code", None)

            # Retry if Gemini server is busy
            if error_code == 503 and attempt < 2:

                wait_time = 5 * (2 ** attempt)

                print(
                    f"Gemini is busy. Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:

                raise

    return None