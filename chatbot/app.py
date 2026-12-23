
import streamlit as st
from model_switching import get_answer

# Page configuration
st.set_page_config(
    page_title="OpenAI and Ollama Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Q&A Chatbot")
st.write("Ask questions using OpenAI or Ollama.")

# Model selection
model_type = st.selectbox(
    "Select AI Model",
    ["ollama", "openai"]
)

# Question input
question = st.text_input("Enter your question:")

# Ask button
if st.button("Ask AI"):
    if question.strip():

        with st.spinner("Generating answer..."):
            try:
                answer = get_answer(
                    question,
                    model_type=model_type
                )

                st.subheader("Answer")
                st.write(answer)

            except (ValueError, RuntimeError, ConnectionError, TimeoutError) as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a question.")
