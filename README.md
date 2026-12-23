# OpenAI and Ollama Q&A Chatbot

## Project Overview

This project is a Generative AI-based Q&A chatbot built using LangChain. It allows users to ask questions and receive answers using either OpenAI or a locally running Ollama model.

The chatbot supports cloud-based and local AI models.

## Features

- Question and Answer chatbot
- OpenAI model integration
- Local Ollama model integration
- Model switching between OpenAI and Ollama
- Streamlit web interface
- Custom prompts using ChatPromptTemplate
- Local model support for offline usage

## Technologies Used

- Python
- LangChain
- OpenAI
- Ollama
- Streamlit
- Python-dotenv

## Project Structure

```text
OpenAI_Ollama_QA_Chatbot/
│
├── chatbot/
│   ├── task1_openai_setup.py
│   ├── task4_ollama_setup.py
│   ├── task5_ollama_qa.py
│   ├── model_switching.py
│   └── app.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Install Ollama and download the local model:

```bash
ollama pull llama3.2:3b
```

## Run the Application

Start the Streamlit application:

```bash
streamlit run chatbot/app.py
```

Select your preferred model and enter a question.

## Model Comparison

| Feature | OpenAI | Ollama Local |
|---|---|---|
| Model | GPT-4o-mini | Llama 3.2 (3B) |
| Internet | Required | Not required after download |
| API Key | Required | Not required |
| Cost | API usage charges | Free local usage |
| Privacy | Data sent to cloud | Data stays on local machine |
| Speed | Depends on API/network | Depends on local hardware |
| Scalability | Easier cloud scaling | Depends on local hardware |

## Conclusion

OpenAI provides powerful cloud-based models and is useful for applications requiring strong performance and scalability.

Ollama allows developers to run open-source models locally without requiring an API key or paying per request.

This project demonstrates how to integrate both cloud-based and local AI models using LangChain.