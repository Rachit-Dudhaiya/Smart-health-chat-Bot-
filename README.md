# Smart-health-chat-Bot-
This is ai chatbot buy using some python library and also ai api key to chat with ai

A clean, responsive, and working implementation of a personal AI chatbot using **Streamlit** and the **Google Gemini API**. This version replaces custom input buttons with Streamlit's native chat interface components (`st.chat_input`) for a seamless user experience.

---

## 🛠️ Features

*   **Native Chat UI:** Uses `st.chat_input` and `st.chat_message` to avoid buggy page refreshes.
*   **Performance Optimization:** Caches the Gemini model list using `@st.cache_resource` so your app doesn't slow down on every message sent.
*   **Smart Model Fallback:** Automatically searches your API access for the best available model, defaulting to newer `gemini-2.5-flash` or `gemini-1.5-flash` variations.

---

## 🚀 Setup & Installation

### 1. Install Dependencies
Make sure you have the required Python libraries installed:
```bash
pip install streamlit google-generativeai python-dotenv

```
2. Create a `.env` file in the root directory of your project and add your Google Gemini API key:
```bash
GEMINI_API_KEY="Your_Gemini_API_Key_Here"
```

3. Run the Streamlit app:
```bash
streamlit run ai_chat.py
```
4. Open your browser and navigate to `http://localhost:8501` to interact with your personal AI chatbot.

5. Enjoy chatting with your AI assistant powered by Google Gemini!
