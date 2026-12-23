
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv
from openai import APIError
import httpx

load_dotenv()

# Prompt with conversation history
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer clearly and accurately."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
])


def get_answer(question, model_type="ollama", chat_history=None):

    if model_type.lower() == "openai":
        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )

    elif model_type.lower() == "ollama":
        llm = ChatOllama(
            model="llama3.2:3b",
            temperature=0
        )

    else:
        raise ValueError("Choose openai or ollama.")

    chain = prompt | llm

    try:
        response = chain.invoke({
            "question": question,
            "chat_history": chat_history or []
        })
        return response.content

    except (APIError, httpx.HTTPError) as e:
        if model_type.lower() == "openai":
            return (
                "OpenAI API unavailable. Check your API credits. "
                f"Error: {e}"
            )

        return f"Ollama error: {e}"


if __name__ == "__main__":

    test_question = "What is Machine Learning?"

    answer = get_answer(test_question, model_type="ollama")

    print("Question:", test_question)
    print("\nAnswer:", answer)
