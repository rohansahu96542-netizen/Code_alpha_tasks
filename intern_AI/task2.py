import re
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

# Sample FAQ dataset
faqs = {
    "What is your return policy?": "Our return policy allows returns within 30 days of purchase.",
    "How can I reset my password?": "You can reset your password by clicking 'Forgot Password' on the login page.",
    "Do you offer international shipping?": "Yes, we ship to most countries worldwide.",
    "What payment methods are accepted?": "We accept credit cards, debit cards, and PayPal."
}

# Preprocessing function
def preprocess(text):
    cleaned = re.sub(rf"[{re.escape(string.punctuation)}]", " ", text.lower())
    tokens = cleaned.split()
    tokens = [t for t in tokens if t not in ENGLISH_STOP_WORDS]
    return " ".join(tokens)

# Preprocess FAQs
faq_questions = list(faqs.keys())
faq_answers = list(faqs.values())
preprocessed_questions = [preprocess(q) for q in faq_questions]

# Vectorize
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(preprocessed_questions)

def chatbot_response(user_input):
    user_processed = preprocess(user_input)
    user_vector = vectorizer.transform([user_processed])
    
    # Compute similarity
    similarities = cosine_similarity(user_vector, faq_vectors)
    best_match_index = similarities.argmax()
    best_score = similarities[0][best_match_index]
    
    if best_score < 0.2:  # threshold for "no good match"
        return "Sorry, I don’t understand your question."
    else:
        return faq_answers[best_match_index]

if __name__ == "__main__":
    print("FAQ Chatbot (type 'exit' to quit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Chatbot: Goodbye!")
            break
        response = chatbot_response(user_input)
        print("Chatbot:", response)
