import streamlit as st
import requests

st.set_page_config(page_title="AI Chat App", layout="centered")

st.title("🤖 AI Chatbot")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Ask something...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Send request to your API
    response = requests.post(
        "http://127.0.0.1:8000/rag-chat",
        json={"message": user_input}
    )

    reply = response.json()["response"]

    # Show AI response
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)

if st.button("Reset Chat"):
    requests.post("http://127.0.0.1:8000/reset")
    st.session_state.messages = []