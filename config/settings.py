import os
from dotenv import load_dotenv

# Load the .env file (assumes .env is in the root folder)
load_dotenv()

OLLAMA_MODEL_NAME = os.getenv("OLLAMA_MODEL_NAME", "gemma:2b")
OLLAMA_TEMPERATURE = float(os.getenv("OLLAMA_TEMPERATURE", "0.8"))

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL_NAME = os.getenv("GROQ_MODEL_NAME", "llama3-8b-8192")
GROQ_TEMPERATURE = float(os.getenv("GROQ_TEMPERATURE", 0.7))