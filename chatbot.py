import time
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"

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
chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        temperature=0.3,
        max_output_tokens=600
    )
)



def get_ai_response(question):

    for attempt in range(3):
        try:
            response = chat.send_message(question)
            return response.text

        except Exception as error:

            error_code = getattr(error, "code", None)

            if error_code == 503 and attempt < 2:
                wait_time = 5 * (2 ** attempt)

                print(
                    f"Gemini is busy. Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:
                raise


    return response.text
