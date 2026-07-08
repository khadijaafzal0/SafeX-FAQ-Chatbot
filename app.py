import os   
import sys
import streamlit as st

# 1. Setup paths so Python can discover the 'chatbot' module
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)

from chatbot.chatbot import SafeXChatbot

# 2. Page Configuration
st.set_page_config(page_title="SafeX FAQ Chatbot", page_icon="🤖")

# FIX: Targets 'logo.jpg' directly from the root assets folder
logo_path = os.path.abspath(os.path.join(ROOT_DIR, "assets", "logo.jpg"))

if os.path.exists(logo_path):
    st.image(logo_path, width=100)
else:
    st.warning("⚠️ Logo image could not be found at root assets folder.")

st.title("SafeX FAQ Chatbot")
st.write("Welcome to the SafeX FAQ Chatbot! Ask me any question related to SafeX")

# 3. Cached Resource Loader
@st.cache_resource
def load_chatbot():
    """
    Loads the chatbot model and dataset using absolute paths to prevent execution directory errors.
    """
    file_path = os.path.join(ROOT_DIR, "data", "SafeX_200_FAQ_Dataset_new.xlsx")
    
    if not os.path.exists(file_path):
        st.error(f"❌ Critical Error: Dataset file not found at: {file_path}")
        return None
        
    try:
        chatbot = SafeXChatbot(file_path)
        return chatbot
    except Exception as e:
        st.error(f"❌ Failed to initialize the chatbot model: {e}")
        return None

bot = load_chatbot()

# 4. Chat Interface Logic
if bot is not None:
    # Initialize session state for chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display historical chat messages on screen rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Handle active User Input
    if user_query := st.chat_input("Ask a question about SafeX"):
        
        # Display and save user message
        st.session_state.messages.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)

        # Display assistant container and response process
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            response_placeholder.markdown("Let me find the answer for you...")
            
            try:
                bot_response = bot.get_response(user_query)
            except Exception as e:
                bot_response = "I'm sorry, I couldn't process your question right now. Please try again later."
                st.error(f"Error during response generation: {e}")
            
            # Replace placeholder text with the actual answer string
            response_placeholder.markdown(bot_response)
        
        # Save assistant response to permanent session history state
        st.session_state.messages.append({"role": "assistant", "content": bot_response})
else:
    st.info("The UI is paused because the chatbot failed to initialize. Please check your data sheet or preprocess file configurations.")   