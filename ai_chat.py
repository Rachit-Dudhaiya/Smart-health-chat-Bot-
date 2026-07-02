import os
import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv

# 1. Setup & Configuration
load_dotenv()

# Initialize Gemini API once at startup
api_key = os.getenv("GEMINI_API_KEY", "")
if not api_key:
    st.error("Missing GEMINI_API_KEY environment variable. Please check your .env file.")
    st.stop()

genai.configure(api_key=api_key)

PREFERRED_MODELS = [
    "gemini-2.5-flash",  # Adding newer, faster default models
    "gemini-1.5-flash",
    "gemini-1.5-pro",
]


# Cache this so we don't call the API network request on every single chat message
@st.cache_resource
def select_model_name():
    try:
        models = [
            model
            for model in genai.list_models()
            if "generateContent" in model.supported_generation_methods
        ]
    except Exception:
        # Fallback if list_models fails due to API restrictions
        return "gemini-1.5-flash"

    if not models:
        return "gemini-1.5-flash"

    name_map = {}
    for model in models:
        name_map[model.name] = model.name
        if model.name.startswith("models/"):
            name_map[model.name[len("models/") :]] = model.name

    for preferred in PREFERRED_MODELS:
        if preferred in name_map:
            return name_map[preferred]

    return models[0].name


def query(user_prompt):
    model_name = select_model_name()
    model = genai.GenerativeModel(model_name)
    response = model.generate_content(user_prompt)
    return response.text


# 2. Streamlit UI Presentation
st.set_page_config(page_title="Personal AI Chat", page_icon="🤖")
st.title("🤖 Smart AI Chat Bot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input using native chat input bar at the bottom
if user_input := st.chat_input("Enter Your Prompt !"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(user_input)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        with st.spinner("AI is thinking..."):
            try:
                result = query(user_input)
                st.markdown(result)
                # Add assistant response to history
                st.session_state.messages.append(
                    {"role": "assistant", "content": result}
                )
            except Exception as exc:
                st.error(f"Error generating response: {str(exc)}")
