
from chatbot import get_ai_response

print("Welcome to the AI Chatbot!")

while True:

    question = input("\nYou: ")

    if question.lower() in ["exit", "quit"]:
        print("Chatbot: Goodbye!")
        break

    try:
        answer = get_ai_response(question)
        print("\nChatbot:", answer)

    except Exception as error:
        print("\nSomething went wrong:", error)
