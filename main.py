from chatbot.chatbot import SafeXChatbot


# rather than writing file path again i ised variable
file_path = "data/SafeX_200_FAQ_Dataset_new.xlsx"

# In SafeXChatbot class loader takes excel data model is made and trained then best match is got lastly we get "answer" field as response.

chatbot = SafeXChatbot(file_path)


print("=" * 50)
print(" Welcome to SafeX AI Chatbot")
print("Ask me anything about SafeX!")
print("Type 'exit' or 'bye' to quit.")
print("=" * 50) # just =========== 50 times

#infinite loop till user says exit bye 
while True:

    # Takes input from the user
    user_question = input("\nYou: ")

    # Convert input to lowercase and check if the user wants to quit
    if user_question.lower() in ["exit", "bye", "quit", "goodbye", "see you later", "farewell", "adios", "sayonara", "au revoir", "ciao", "arrivederci", "tschüss", "do svidaniya", "zàijiàn", "annyeong", "sampai jumpa"]:
        print("\nChatbot: Thank you for using SafeX AI Chatbot. Have a great day! 😊")
        break

    # Get chatbot response
    response = chatbot.get_response(user_question)

    # Display chatbot response
    print(f"\nChatbot: {response}")