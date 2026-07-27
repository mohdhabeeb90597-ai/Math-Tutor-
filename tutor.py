import streamlit as st
import requests

st.set_page_config(page_title="Math Tutor Chatbot", page_icon="📘")

st.title("📘 Math Tutor Chatbot")
st.write("**Description:** Solves math problems step by step.")

SYSTEM_PROMPT = """
You are a Math Tutor Chatbot.
Solve all math problems step by step.
Explain each step clearly.
If the question is not related to mathematics, politely reply that you only assist with math.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask a math question...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(st.session_state.messages)

    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "llama3.2",
            "messages": messages,
            "stream": False
        }
    )

    if response.status_code == 200:
        answer = response.json()["message"]["content"]
    else:
        answer = "Error: Unable to connect to Ollama."

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )