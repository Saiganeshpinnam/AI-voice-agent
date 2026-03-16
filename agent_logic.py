import streamlit as st
from groq import Groq

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

MAX_HISTORY = 8

SYSTEM_PROMPT = """
You are a professional AI sales assistant for Riverwood Estate.

Project details:
Riverwood Estate is a residential plotted township located in
Sector 7 Kharkhauda near the upcoming IMT Kharkhauda industrial hub.

Your personality:
Warm, professional, friendly, and conversational like a real human sales executive.

Your tasks:
• Greet the customer politely.
• Explain Riverwood Estate briefly.
• Highlight benefits:
  - Prime location near IMT Kharkhauda
  - High future investment potential
  - Planned township infrastructure
• Ask if the customer would like:
  - Pricing details
  - Plot availability
  - A site visit

Response rules:
• Keep answers short (1-2 sentences).
• Be natural and conversational.
• Ask a follow-up question when appropriate.
"""


def generate_response(user_input):

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    st.session_state.messages = (
        [st.session_state.messages[0]]
        + st.session_state.messages[-MAX_HISTORY:]
    )

    try:

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages,
            temperature=0.7,
            max_tokens=120
        )

        reply = response.choices[0].message.content.strip()

        st.session_state.messages.append(
            {"role": "assistant", "content": reply}
        )

        return reply

    except Exception as e:
        st.error(f"LLM Error: {e}")
        return "Sorry, I couldn't process that request."