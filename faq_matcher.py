
import json
import re
import nltk

from pathlib import Path
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# =====================================================
# DOWNLOAD REQUIRED NLTK RESOURCES
# =====================================================

for resource in ["stopwords", "wordnet", "omw-1.4"]:
    nltk.download(resource, quiet=True)


# =====================================================
# INITIALIZE NLP TOOLS
# =====================================================

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()


# =====================================================
# LOAD FAQ DATASET
# =====================================================

DATA_FILE = Path(__file__).parent / "faq_data.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    faqs = json.load(file)


# =====================================================
# VALIDATE DATASET
# =====================================================

if not isinstance(faqs, list) or not faqs:
    raise ValueError("faq_data.json must contain a non-empty list.")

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

        if isinstance(question, str):
            questions.append(question)
            answers.append(faq["answer"])


if not questions:
    raise ValueError("No FAQ questions found in the dataset.")


# =====================================================
# TEXT PREPROCESSING
# =====================================================

def preprocess_text(text):

    text = text.lower().strip()

    # Normalize common typing shortcuts
    text = re.sub(r"\bwt\b", "what", text)
    text = re.sub(r"\bwht\b", "what", text)
    text = re.sub(r"\bu\b", "you", text)
    text = re.sub(r"\bur\b", "your", text)

    # Normalize VS Code variations
    text = re.sub(r"\bvs\s*code\b", "visual studio code", text)
    text = re.sub(r"\bvscode\b", "visual studio code", text)
    text = re.sub(r"\bvisualstudio\s*code\b", "visual studio code", text)

    # Remove punctuation and special characters
    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    words = text.split()

    processed_words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(processed_words)


# =====================================================
# PREPROCESS FAQ QUESTIONS
# =====================================================

processed_questions = [
    preprocess_text(question)
    for question in questions
]

faq_token_sets = [
    set(question.split())
    for question in processed_questions
]

if not any(processed_questions):
    raise ValueError("No valid questions after preprocessing.")


# =====================================================
# TF-IDF VECTORIZATION
# =====================================================

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2)
)

faq_vectors = vectorizer.fit_transform(processed_questions)


# =====================================================
# FIND BEST FAQ MATCH
# =====================================================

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

    valid_matches = []

    # Check meaningful word overlap
    for index, faq_tokens in enumerate(faq_token_sets):

        common_words = query_tokens.intersection(faq_tokens)

        overlap_ratio = len(common_words) / len(query_tokens)

        # Require stronger overlap to avoid unrelated FAQ answers
        if common_words and overlap_ratio >= 0.60:
            valid_matches.append(index)

    # No meaningful match found
    if not valid_matches:
        return None

    # Find the best candidate
    best_index = max(
        valid_matches,
        key=lambda index: similarities[index]
    )

    best_score = float(similarities[best_index])

    # Reject weak matches
    if best_score < threshold:
        return None

    return {
        "question": questions[best_index],
        "answer": answers[best_index],
        "similarity": round(best_score, 3)
    }
