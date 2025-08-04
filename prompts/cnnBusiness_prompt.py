from langchain_core.prompts import PromptTemplate

cnnBusiness_prompt = PromptTemplate(
    input_variables=["article"],
    template="""
Given the following news article:

{article}

Answer the following in JSON format:
1. From the above news article extract the revenue of Apple and Microsoft.
2. What is the "stock rose" for Apple and Microsoft by 2028?
3. Provide the data in a valid JSON format with keys: "revenue", "stock_rise".
"""
)
