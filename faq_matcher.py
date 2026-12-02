
import json
import re
import nltk

from pathlib import Path
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Download required NLTK resources
for resource in ["stopwords", "wordnet", "omw-1.4"]:
    nltk.download(resource, quiet=True)


# Initialize NLP tools
stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()


# Load FAQ dataset
DATA_FILE = Path(__file__).parent / "faq_data.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    faqs = json.load(file)


# Validate dataset
if not isinstance(faqs, list) or not faqs:
    raise ValueError("faq_data.json must contain a non-empty list.")

# Expand multiple questions into individual question-answer pairs
questions = []
answers = []

for index, faq in enumerate(faqs):

    if not isinstance(faq, dict):
        raise ValueError(f"Invalid FAQ entry at position {index}.")

    if "questions" not in faq or "answer" not in faq:
        raise ValueError(
            f"FAQ entry {index} must contain 'questions' and 'answer'."
        )

    if not isinstance(faq["questions"], list):
        raise ValueError(
            f"'questions' at position {index} must be a list."
        )

    for question in faq["questions"]:
        questions.append(question)
        answers.append(faq["answer"])


if not questions:
    raise ValueError("No FAQ questions found in the dataset.")


# Text preprocessing
def preprocess_text(text):

    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    words = text.split()

    processed_words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(processed_words)


# Preprocess FAQ questions
processed_questions = [
    preprocess_text(question)
    for question in questions
]
# Store meaningful words from each FAQ question
faq_token_sets = [
    set(question.split())
    for question in processed_questions
]

if not any(processed_questions):
    raise ValueError("No valid questions after preprocessing.")


# TF-IDF vectorization
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(processed_questions)


# Find best matching FAQ

# Find best matching FAQ
def find_best_match(user_question, threshold=0.30):

    processed_query = preprocess_text(user_question)

    if not processed_query.strip():
        return None

    query_tokens = set(processed_query.split())

    if not query_tokens:
        return None

    query_vector = vectorizer.transform([processed_query])

    similarities = cosine_similarity(
        query_vector,
        faq_vectors
    ).flatten()

    # Consider only FAQs with meaningful word overlap
    valid_matches = []

    for index, faq_tokens in enumerate(faq_token_sets):

        common_words = query_tokens.intersection(faq_tokens)

        overlap_ratio = len(common_words) / len(query_tokens)

        if common_words and overlap_ratio >= 0.5:
            valid_matches.append(index)

    # No meaningful FAQ match found
    if not valid_matches:
        return None

    # Find the most similar FAQ among valid candidates
    best_index = max(
        valid_matches,
        key=lambda index: similarities[index]
    )

    best_score = float(similarities[best_index])

    if best_score < threshold:
        return None

    return {
        "question": questions[best_index],
        "answer": answers[best_index],
        "similarity": round(best_score, 3)
    }
