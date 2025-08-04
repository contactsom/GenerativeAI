from langchain_groq import ChatGroq
from config.settings import GROQ_API_KEY, GROQ_MODEL_NAME, GROQ_TEMPERATURE

def get_groq_llm():
    return ChatGroq(
        api_key=GROQ_API_KEY,
        model=GROQ_MODEL_NAME,
        temperature=GROQ_TEMPERATURE
    )
