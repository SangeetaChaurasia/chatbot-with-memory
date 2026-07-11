# 💬 Gemini Streamlit Chatbot

A simple memory-enabled chatbot built with [Streamlit](https://streamlit.io/) and Google's [Gemini API](https://ai.google.dev/). The app keeps the full conversation history in session state, so the model "remembers" earlier messages within a chat session.

## Features

- Chat interface using Streamlit's native `st.chat_message` / `st.chat_input`
- Conversation memory maintained across turns (in-session)
- Sidebar button to clear the conversation
- Graceful error handling if the API call fails

## Demo

```
streamlit run chatbot_app.py
```

## Requirements

- Python 3.9+
- A Google Gemini API key ([get one here](https://aistudio.google.com/app/apikey))

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key**

   Create a `.env` file in the project root:

   ```
   GEMINI_API_KEY=your_api_key_here
   ```

   > The app uses `google-genai`'s `Client()`, which automatically reads the API key from the `GEMINI_API_KEY` environment variable via `python-dotenv`.

5. **Run the app**

   ```bash
   streamlit run chatbot_app.py
   ```

   Streamlit will open the app in your browser at `http://localhost:8501`.

## Project Structure

```
.
├── chatbot_app.py     # Main Streamlit app
├── requirements.txt    # Python dependencies
├── .env                # Your API key (not committed to git)
└── README.md
```

## Notes

- Conversation history is stored in `st.session_state`, so it resets when you refresh the browser or start a new session.
- Click **🗑️ Clear conversation** in the sidebar to reset the chat manually.
- Make sure `.env` is added to your `.gitignore` so your API key is never pushed to GitHub.

## License

MIT License — feel free to use and modify this project.
