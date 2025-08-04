from langchain_ollama import OllamaLLM

from config.settings import OLLAMA_MODEL_NAME, OLLAMA_TEMPERATURE

def get_ollama_llm():
    return OllamaLLM(model=OLLAMA_MODEL_NAME, temperature=OLLAMA_TEMPERATURE)
