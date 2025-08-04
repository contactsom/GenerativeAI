from llm.ollama_model import get_ollama_llm
from llm.groq_model import get_groq_llm
from usecases.capital_usecase import run_capital_query
from usecases.cnn_usecase import run_cnnBusiness_query


def main():
    place1 = "India"
    place2 = "USA"
    url="https://edition.cnn.com/2025/07/09/investing/nvidia-is-the-first-usd4-trillion-company"

    groq_llm = get_groq_llm()
    ollama_llm = get_ollama_llm()

    run_capital_query(groq_llm, "Groq", place1, place2)
    run_capital_query(ollama_llm, "Ollama", place1, place2)

    run_cnnBusiness_query(ollama_llm,"Ollama",url)

if __name__ == "__main__":
    main()
