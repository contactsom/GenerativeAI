import json
import re

def clean_and_parse_json(text):
    try:
        # Remove triple backticks and language tags like ```json
        cleaned_text = re.sub(r"```[a-zA-Z]*", "", text).strip("` \n")
        return json.loads(cleaned_text)
    except json.JSONDecodeError as e:
        print("❌ JSON decode error:", e)
        print("⚠️ Raw model output:", text)
        return None
