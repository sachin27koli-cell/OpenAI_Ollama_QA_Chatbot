from langchain_ollama import ChatOllama

# Initialize local Ollama model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Send a test question
response = llm.invoke(
    "Hello! Introduce yourself in simple English."
)

# Display the response
print("Ollama Response:")
print(response.content)