import os
import json
import requests
import streamlit as st

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://ollama:11434"
)

MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2:1b"
)

MAX_HISTORY = 6

st.set_page_config(
    page_title="Kanumuri AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Kanumuri AI Chatbot")

st.caption(
    "Powered by Ollama | Kanumuri AI Tech"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask your question...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        placeholder = st.empty()
        full_response = ""

        try:
            history = st.session_state.messages[-MAX_HISTORY:]

            with requests.post(
                f"{OLLAMA_URL}/api/chat",
                json={
                    "model": MODEL,
                    "messages": history,
                    "stream": True,
                    "options": {
                        "num_ctx": 1024,
                        "num_predict": 120,
                        "temperature": 0.3
                    }
                },
                stream=True,
                timeout=(10, 180)
            ) as response:

                response.raise_for_status()

                for line in response.iter_lines():

                    if not line:
                        continue

                    data = json.loads(line)

                    token = data.get(
                        "message", {}
                    ).get("content", "")

                    full_response += token

                    placeholder.markdown(
                        full_response + "▌"
                    )

                    if data.get("done"):
                        break

            placeholder.markdown(full_response)

        except (requests.RequestException, ValueError):

            if full_response:
                placeholder.markdown(full_response)
                st.warning(
                    "The response was interrupted."
                )
            else:
                full_response = ""
                st.error(
                    "Unable to connect to Ollama. "
                    "Please try again."
                )

        if full_response:
            st.session_state.messages.append({
                "role": "assistant",
                "content": full_response
            })

if st.button("Clear Conversation"):

    st.session_state.messages = []
    st.rerun()
