from chatbot.preprocess import DataPreprocessor
from chatbot.model import FAQModel


class SafeXChatbot:
    """
    Main chatbot class.
    Combines the dataset and the AI model.
    """

    def __init__(self, file_path):

        # Load dataset
        loader = DataPreprocessor(file_path)
        self.df = loader.load_data()

        # Create AI model
        self.model = FAQModel()

        # Train model using FAQ questions
        self.model.train(self.df["Question"])

    def get_response(self, user_question):
        result = self.model.find_best_match(user_question)
        print(result)
        best_match_index, best_score = result
        if best_score < 0.4:#used  0.4 as threshhold in case user asks a question that is not in the dataset, the chatbot will return a default response.
            return "I'm sorry, I don't have an answer for that. Please try asking Company relevant FAQs."
        else:
            return self.df.iloc[best_match_index]["Answer"]
        #used iloc because the best_match_index is an integer index, and iloc allows us to access rows by their integer position in the DataFrame.  