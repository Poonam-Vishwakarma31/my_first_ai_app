
import os
import streamlit as st
from groq import Groq

# Easy settings to change
APP_TITLE = "My AI Assistant"
MODEL = "openai/gpt-oss-20b"

# Page settings
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🤖"
)

st.title(f"🤖 {APP_TITLE}")
st.write("Your simple AI assistant. Choose a task and enter your text.")

# Choose what the AI should do
task = st.selectbox(
    "Choose your task",
    ["Summarize", "Translate into Hindi", "Write an email"]
)

# Text box
user_text = st.text_area(
    "Enter your text here",
    placeholder="Type or paste your text...",
    height=180
)

# Go button
if st.button("Go", type="primary"):

    if not user_text.strip():
        st.warning("Please enter some text first.")

    elif not os.getenv("GROQ_API_KEY"):
        st.error(
            "The AI key is missing. Please add GROQ_API_KEY "
            "in your Render environment settings."
        )

    else:
        try:
            client = Groq(
                api_key=os.environ["GROQ_API_KEY"]
            )

            prompts = {
                "Summarize": "Summarize the following text in simple English:",
                "Translate into Hindi": "Translate the following text into natural Hindi:",
                "Write an email": "Write a short, professional email based on these details:"
            }

            with st.spinner("AI is working..."):

                response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "user",
                            "content": f"{prompts[task]}\n\n{user_text}"
                        }
                    ]
                )

                answer = response.choices[0].message.content

            st.subheader("AI Answer")
            st.write(answer)

        except Exception:
            st.error(
                "Sorry, something went wrong. Please try again."
            )
