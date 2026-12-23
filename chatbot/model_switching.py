from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer clearly and accurately."),
    ("human", "{question}")
])


def get_answer(question, model_type="ollama"):

    # Select model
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
        raise ValueError("Invalid model type. Choose openai or ollama.")

    # Create chain
    chain = prompt | llm

    # Generate answer
    response = chain.invoke({"question": question})

    return response.content


# Test Ollama model
if __name__ == "__main__":

    test_question = "What is Machine Learning?"

    answer = get_answer(test_question, model_type="ollama")

    print("Question:", test_question)
    print("\nAnswer:", answer)