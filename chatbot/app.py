
import streamlit as st
from model_switching import get_answer
from langchain_core.messages import HumanMessage, AIMessage

st.set_page_config(
    page_title="OpenAI and Ollama Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Q&A Chatbot")
st.write("Ask questions using OpenAI or Ollama.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Model selection
model_type = st.selectbox(
    "Select AI Model",
    ["ollama", "openai"],
    index=0
)

# Clear chat
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
question = st.chat_input("Ask your question...")

if question:

    # Convert previous messages into LangChain messages
    chat_history = []

    for message in st.session_state.messages:
        if message["role"] == "user":
            chat_history.append(
                HumanMessage(content=message["content"])
            )
        else:
            chat_history.append(
                AIMessage(content=message["content"])
            )

    # Save and display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate contextual answer
    with st.chat_message("assistant"):
        with st.spinner("Generating answer..."):

            answer = get_answer(
                question,
                model_type=model_type,
                chat_history=chat_history
            )

            st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
