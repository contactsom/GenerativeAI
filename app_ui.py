import streamlit as st
from llm.ollama_model import get_ollama_llm
from llm.groq_model import get_groq_llm
from usecases.cnn_usecase import run_cnnBusiness_query
from usecases.capital_usecase import run_capital_query
from usecases.file_extraction_usecase import extract_text_from_txt, extract_text_from_pdf
from utils.json_utils import clean_and_parse_json

# Set page config
st.set_page_config(page_title="AI Assistant", layout="wide")
st.title("🧠 OM's AI-Powered Assistant")

tab1, tab2, tab3 = st.tabs(["📍 Country Capital Info", "📈 CNN Business Insights", "📄 File Q&A"])

# -------- Tab 1: Capital Info --------
with tab1:
    st.subheader("Get Capital Information")
    place1 = st.text_input("Enter the First Country ", "India")
    place2 = st.text_input("Enter the Second Country ", "USA")

    if st.button("Get Country Capital"):
        llm = get_ollama_llm()
        response = run_capital_query(llm, "Ollama", place1, place2)
        if response:
            st.success("Response from LLM:")
            st.write(response)
        else:
            st.error("No valid response received from model.")

# -------- Tab 2: CNN Business Insights --------
with tab2:
    st.subheader("CNN Article Analyzer")
    url = st.text_input("Provide Business Article URL", "")

    if st.button("Analyze Article"):
        llm = get_ollama_llm()
        raw_response = run_cnnBusiness_query(llm, "Ollama", url)

        if raw_response:
            parsed = clean_and_parse_json(str(raw_response)) if isinstance(raw_response, str) else raw_response

            if isinstance(parsed, dict):
                st.success("✅ Parsed JSON Response:")
                st.json(parsed)
            else:
                st.error("❌ Model returned an invalid or unparsable response.")
                st.write(raw_response)
        else:
            st.error("No response received from the model.")

# -------- Tab 3: File Q&A --------
with tab3:
    st.subheader("Upload PDF/TXT and Ask Questions")

    uploaded_files = st.file_uploader("Upload one or more PDF or TXT files", type=["pdf", "txt"], accept_multiple_files=True)
    user_prompt = st.text_area("Enter your question/prompt here")

    if st.button("Analyze Files"):
        if uploaded_files and user_prompt:
            all_text = ""
            for uploaded_file in uploaded_files:
                if uploaded_file.name.endswith(".pdf"):
                    text = extract_text_from_pdf(uploaded_file)
                else:
                    text = extract_text_from_txt(uploaded_file)

                if text.startswith("❌"):
                    st.error(f"Error in file {uploaded_file.name}: {text}")
                    continue

                all_text += f"\n\n--- File: {uploaded_file.name} ---\n\n{text}"

            if all_text:
                llm = get_ollama_llm()
                combined_prompt = f"Given the following documents:\n\n{all_text}\n\n{user_prompt}"
                try:
                    response = llm.invoke(combined_prompt)
                    st.success("Model Response:")
                    st.write(response)
                except Exception as e:
                    st.error(f"❌ LLM Error: {str(e)}")
            else:
                st.warning("No valid content extracted from uploaded files.")
        else:
            st.warning("Please upload at least one file and enter a prompt.")
