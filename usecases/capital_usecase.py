from prompts.capital_prompt import capital_prompt

def run_capital_query(llm, provider_name: str, place1: str, place2: str):
    try:
        chain = capital_prompt | llm
        response = chain.invoke({"place1": place1, "place2": place2})
        return {
            "provider": provider_name,
            "response": response
        }
    except Exception as e:
        return {
            "provider": provider_name,
            "error": str(e)
        }

