import streamlit as st
from dotenv import load_dotenv
from google import genai

# --- Setup ---
load_dotenv()

st.set_page_config(page_title="Gemini Chatbot", page_icon="💬")
st.title("💬 Gemini Chatbot")
st.caption("A simple memory-enabled chatbot built with Streamlit + Gemini")

# Create the client once and cache it across reruns
@st.cache_resource
def get_client():
    return genai.Client()

client = get_client()

# --- Conversation state ---
# Same shape as the notebook: list of {"role": ..., "parts": [{"text": ...}]}
if "conversation" not in st.session_state:
    st.session_state.conversation = []


def chat(user_message: str) -> str:
    """Send a user message to Gemini, keeping full conversation history for memory."""
    st.session_state.conversation.append(
        {"role": "user", "parts": [{"text": user_message}]}
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=st.session_state.conversation,
        )
        reply = response.text
    except Exception as e:
        reply = f"Sorry, something went wrong: {e}"
        # Don't keep a broken turn in memory
        st.session_state.conversation.pop()
        return reply

    st.session_state.conversation.append(
        {"role": "model", "parts": [{"text": reply}]}
    )
    return reply


# --- Sidebar controls ---
with st.sidebar:
    st.subheader("Options")
    if st.button("🗑️ Clear conversation"):
        st.session_state.conversation = []
        st.rerun()

# --- Render existing chat history ---
for message in st.session_state.conversation:
    role = "user" if message["role"] == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message["parts"][0]["text"])

# --- Chat input ---
user_message = st.chat_input("Type your message...")

if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = chat(user_message)
        st.markdown(reply)
