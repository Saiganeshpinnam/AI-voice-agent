import streamlit as st
from agent_logic import generate_response
from gtts import gTTS
import os

st.set_page_config(page_title="Riverwood AI Voice Agent")

st.title("🏡 Riverwood AI Voice Agent")
st.caption("Conversational assistant for Riverwood Estate customers")

# Initialize history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display chat history
for sender, msg in st.session_state.chat_history:

    if sender == "user":
        with st.chat_message("user"):
            st.write(msg)

    else:
        with st.chat_message("assistant"):
            st.write(msg)

# Chat input (prevents reload feeling)
user_prompt = st.chat_input("Ask about Riverwood Estate...")

if user_prompt:

    # Show user message
    with st.chat_message("user"):
        st.write(user_prompt)

    st.session_state.chat_history.append(("user", user_prompt))

    # Generate response
    response = generate_response(user_prompt)

    # Show AI response
    with st.chat_message("assistant"):
        st.write(response)

        # TTS
        tts = gTTS(response)
        tts.save("response.mp3")

        audio_file = open("response.mp3", "rb")
        st.audio(audio_file.read(), format="audio/mp3")

    st.session_state.chat_history.append(("assistant", response))