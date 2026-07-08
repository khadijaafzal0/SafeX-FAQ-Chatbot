# Import the pandas library
import pandas as pd


class DataPreprocessor:
    """
    A class responsible for loading and preparing
    the FAQ dataset for the chatbot.
    """

    def __init__(self, file_path):
        """
        Constructor
        file_path -> Path of the Excel dataset
        """
        self.file_path = file_path
        self.df = None  # Initialize self.df as None

    def load_data(self):
        """
        Reads the Excel dataset and returns
        it as a Pandas DataFrame.
        """
        # 1. Read the excel file into a local variable 'df'
        df = pd.read_excel(self.file_path)
        
        # FIX: Fill NaNs on the local 'df' variable first, 
        # then permanently assign it to 'self.df'
        df = df.fillna("") 
        self.df = df  

        return self.df