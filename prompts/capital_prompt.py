from langchain_core.prompts import PromptTemplate

capital_prompt = PromptTemplate(
    input_variables=["place1", "place2"],
    template="""
Answer the following questions in detail:

1. What is the capital of {place1}?
2. What is the capital of {place2}?

Also describe each capital's historical significance, geographical location, and political importance in about 100 words.
"""
)
