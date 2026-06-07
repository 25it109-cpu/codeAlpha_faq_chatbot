# chatbot_engine.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from faq_data import faqs

questions = [f["question"] for f in faqs]
answers   = [f["answer"]   for f in faqs]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(questions)

def get_answer(user_input):
    user_vec = vectorizer.transform([user_input])
    scores   = cosine_similarity(user_vec, tfidf_matrix)
    best_idx = scores.argmax()
    best_score = scores[0][best_idx]

    if best_score < 0.1:
        return "Sorry, I don't have an answer for that."
    return answers[best_idx]