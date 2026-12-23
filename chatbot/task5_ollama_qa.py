from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

# 1. Initialize Ollama model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# 2. Create prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer clearly and accurately."),
    ("human", "{question}")
])

# 3. Create chain
chain = prompt | llm

# 4. Ask a question
question = "What is Artificial Intelligence?"

# 5. Generate answer
response = chain.invoke({"question": question})

print("Question:", question)
print("\nAnswer:", response.content)