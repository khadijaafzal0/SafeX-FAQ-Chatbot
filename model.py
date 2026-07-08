from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class FAQModel:

    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.question_vectors = None

    def train(self, questions):
        self.question_vectors = self.vectorizer.fit_transform(questions)

    def find_best_match(self, user_question):
        """
        Finds the most relevant FAQ question.
        """

        # Convert user question into a vector
        user_vector = self.vectorizer.transform([user_question])

        # Calculate similarity
        similarity_scores = cosine_similarity(user_vector, self.question_vectors)

        # Find highest score
        best_match_index = similarity_scores.argmax()

        # Get highest similarity value
        best_score = similarity_scores[0][best_match_index]

        return best_match_index,best_score  