
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load API key from .env
load_dotenv()

# Initialize OpenAI chat model
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# Test the model
response = llm.invoke("Hello! Introduce yourself in one sentence.")

print("OpenAI Response:")
print(response.content)
