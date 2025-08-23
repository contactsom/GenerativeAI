import streamlit as st
from datetime import datetime
import uuid
from llm.ollama_model import get_ollama_llm
from usecases.cnn_usecase import run_cnnBusiness_query
from usecases.capital_usecase import run_capital_query
from usecases.file_extraction_usecase import extract_text_from_txt, extract_text_from_pdf
from utils.json_utils import clean_and_parse_json


# ------------------ Session State ------------------
def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())


# ------------------ Cached LLM ------------------
@st.cache_data(ttl=3600)
def cached_llm_response(prompt: str) -> str:
    llm = get_ollama_llm()  # create LLM inside cached function
    try:
        return llm.invoke(prompt)
    except Exception as e:
        return f"❌ LLM Error: {str(e)}"


# ------------------ Sidebar ------------------
def render_sidebar():
    with st.sidebar:
        st.header("Chat Controls")
        if st.button("Clear Chat", key="clear_chat"):
            st.session_state.messages = []
            st.rerun()


# ------------------ Main UI ------------------
def render_main_ui():
    st.set_page_config(page_title="AI Assistant", layout="wide")
    st.title("🧠 OM's AI-Powered Assistant")

    tab1, tab2, tab3 = st.tabs(["📍 Country Capital Info", "📈 CNN Business Insights", "📄 File Q&A"])

    # -------- Tab 1: Capital Info --------
    with tab1:
        st.subheader("Get Capital Information")
        place1 = st.text_input("Enter the First Country ", "India")
        place2 = st.text_input("Enter the Second Country ", "USA")

        if st.button("Get Country Capital"):
            prompt_text = f"Get capital info for {place1} and {place2}"
            response = cached_llm_response(prompt_text)

            st.session_state.messages.append({"prompt": prompt_text, "response": response})
            st.success("Response from LLM:")
            st.write(response)

    # -------- Tab 2: CNN Business Insights --------
    with tab2:
        st.subheader("CNN Article Analyzer")
        url = st.text_input("Provide Business Article URL", "")

        if st.button("Analyze Article"):
            if url.strip():
                prompt_text = f"Analyze CNN article at {url}"
                raw_response = cached_llm_response(prompt_text)

                parsed = clean_and_parse_json(str(raw_response)) if isinstance(raw_response, str) else raw_response
                st.session_state.messages.append({"prompt": prompt_text, "response": parsed})

                if isinstance(parsed, dict):
                    st.success("✅ Parsed JSON Response:")
                    st.json(parsed)
                else:
                    st.error("❌ Invalid or unparsable response")
                    st.write(raw_response)
            else:
                st.warning("Please provide a URL.")

    # -------- Tab 3: File Q&A --------
    with tab3:
        st.subheader("Upload PDF/TXT and Ask Questions")
        uploaded_files = st.file_uploader("Upload PDF or TXT files", type=["pdf", "txt"], accept_multiple_files=True)
        user_prompt = st.text_area("Enter your question/prompt here")

        if st.button("Analyze Files"):
            if uploaded_files and user_prompt.strip():
                all_text = ""
                for uploaded_file in uploaded_files:
                    if uploaded_file.name.endswith(".pdf"):
                        text = extract_text_from_pdf(uploaded_file)
                    else:
                        text = extract_text_from_txt(uploaded_file)

                    if text.startswith("❌"):
                        st.error(f"Error in {uploaded_file.name}: {text}")
                        continue

                    all_text += f"\n\n--- File: {uploaded_file.name} ---\n\n{text}"

                if all_text:
                    combined_prompt = f"Given the following documents:\n\n{all_text}\n\n{user_prompt}"
                    response = cached_llm_response(combined_prompt)
                    st.session_state.messages.append({"prompt": user_prompt, "response": response})
                    st.success("Model Response:")
                    st.write(response)
                else:
                    st.warning("No valid content extracted from files.")
            else:
                st.warning("Upload at least one file and enter a prompt.")

    # -------- Chat History --------
    with st.expander("💬 Chat History", expanded=True):
        for message in st.session_state.messages:
            st.markdown(f"**User:** {message['prompt']}")
            st.markdown(f"**Assistant:** {message['response']}")
            st.markdown("---")


# ------------------ Main App ------------------
def main():
    initialize_session_state()
    render_sidebar()
    render_main_ui()


if __name__ == "__main__":
    main()
