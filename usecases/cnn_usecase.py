# cnn_usecase.py
from langchain_core.prompts import PromptTemplate
from newspaper import Article

from prompts.cnnBusiness_prompt import cnnBusiness_prompt


def extract_article_text(url):
    try:
        article = Article(url)
        article.download()
        article.parse()
        return article.text
    except Exception as e:
        print(f"❌ Failed to extract article: {e}")
        return None

def run_cnnBusiness_query(llm, provider_name: str, url: str):
    try:
        article_text = extract_article_text(url)
        if not article_text:
            return "❌ Could not extract article content."

        chain = cnnBusiness_prompt | llm
        response = chain.invoke({"article": article_text})  # ✅ Correct variable
        print(f"---- Output from {provider_name} ----")
        print(response)
        return response
    except Exception as e:
        print(f"Error from {provider_name}: {str(e)}")
        return None
