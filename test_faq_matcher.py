
from faq_matcher import find_best_match

test_questions = [
    "What is AI?",
    "Can you explain artificial intelligence?",
    "What is Python?",
    "Tell me about machine learning",
    "What is the weather on Mars?"
]

for question in test_questions:
    print("\nUser:", question)

    result = find_best_match(question)

    if result:
        print("Matched FAQ:", result["question"])
        print("Answer:", result["answer"])
        print("Similarity:", result["similarity"])
    else:
        print("No matching FAQ found.")
