import streamlit as st
from chatbot import GeminiChatbot
from memory import ChatMemory

st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")

st.title("🤖 Intermediate Gemini AI Chatbot")

if "bot" not in st.session_state:
    st.session_state.bot = GeminiChatbot()

if "memory" not in st.session_state:
    st.session_state.memory = ChatMemory()

for msg in st.session_state.memory.get_history():
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask something...")

if user_input:

    st.session_state.memory.add_message("user", user_input)

    with st.chat_message("user"):
        st.write(user_input)

    response = st.session_state.bot.ask(user_input)

    st.session_state.memory.add_message("assistant", response)

    with st.chat_message("assistant"):
        st.write(response)

col1, col2 = st.columns(2)

with col1:
    if st.button("🗑️ Clear Chat"):
        st.session_state.memory.clear()
        st.session_state.bot = GeminiChatbot()

with col2:
    if st.button("💾 Save Chat"):

        with open("chat_history.txt", "w") as f:

            for msg in st.session_state.memory.get_history():
                f.write(f"{msg['role']}: {msg['content']}\n")

        st.success("Chat saved!")