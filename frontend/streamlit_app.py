import streamlit as st
import requests
import uuid

API_URL = "http://127.0.0.1:8000/chat"

# Page config
st.set_page_config(
    page_title="LLM Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ---- SIDEBAR ----
with st.sidebar:
    st.title("⚙️ Controls")

    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())

    st.write("**Session ID:**")
    st.code(st.session_state.session_id[:8])

    if st.button("🔄 New Chat"):
        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.chat_history = []
        st.rerun()

    st.markdown("---")
    st.markdown("### 🧠 Features")
    st.markdown("""
    - LLM Streaming  
    - Memory (Session-based)  
    - Logging & Evaluation  
    - FastAPI Backend  
    """)

# ---- MAIN UI ----
st.markdown(
    "<h1 style='text-align: center;'>🤖 LLM Chatbot</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align: center; color: gray;'>Production-ready AI chatbot with memory and streaming</p>",
    unsafe_allow_html=True
)

# Init chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Chat container
chat_container = st.container()

with chat_container:
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            with st.chat_message("user"):
                st.markdown(msg["content"])
        else:
            with st.chat_message("assistant"):
                st.markdown(msg["content"])

# ---- INPUT ----
col1, col2 = st.columns([10, 1])

with col1:
    user_input = st.chat_input("Type your message...")

# ---- HANDLE INPUT ----
if user_input:
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    payload = {
        "session_id": st.session_state.session_id,
        "message": user_input
    }

    try:
        response = requests.post(API_URL, json=payload, stream=True, timeout=30)

        with st.chat_message("assistant"):
            placeholder = st.empty()
            full_response = ""

            for chunk in response.iter_content(chunk_size=1, decode_unicode=True):
                if chunk:
                    full_response += chunk
                    placeholder.markdown(full_response + "▌")  # typing cursor

            placeholder.markdown(full_response)

        # Save history
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": full_response
        })

    except requests.exceptions.RequestException:
        st.error("⚠️ Backend not responding. Please try again.")