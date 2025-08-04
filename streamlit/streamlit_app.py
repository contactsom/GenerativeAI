import streamlit as st
from datetime import datetime
import uuid


# Initialize session state for chat history
def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())


# Function to process user prompt (placeholder for actual processing logic)
@st.cache_data(ttl=3600)  # Cache responses for 1 hour
def process_prompt(prompt: str, session_id: str) -> str:
    # Replace this with your actual prompt processing logic (e.g., LLM call)
    return f"Response to: {prompt} (Processed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')})"


# Function to render the sidebar
def render_sidebar():
    with st.sidebar:
        st.header("Chat Controls")
        if st.button("Clear Chat", key="clear_chat"):
            st.session_state.messages = []
            st.rerun()


# Main UI rendering function
def render_main_ui():
    st.set_page_config(page_title="Prompt Response App", layout="wide")
    st.title("Prompt Response Interface")
    st.markdown("Enter your prompt below and view the responses in real-time.")

    # Render chat history
    with st.container():
        st.subheader("Chat History")
        for message in st.session_state.messages:
            with st.chat_message("user"):
                st.markdown(message["prompt"])
            with st.chat_message("assistant"):
                st.markdown(message["response"])

    # Input form at the bottom
    with st.container():
        st.markdown("---")
        with st.form(key="prompt_form", clear_on_submit=True):
            prompt = st.text_area("Your Prompt:", height=100, placeholder="Type your prompt here...")
            submit_button = st.form_submit_button("Submit Prompt")

            if submit_button and prompt.strip():
                response = process_prompt(prompt, st.session_state.session_id)
                st.session_state.messages.append({"prompt": prompt, "response": response})
                st.rerun()


# Main app logic
def main():
    initialize_session_state()
    render_sidebar()
    render_main_ui()


if __name__ == "__main__":
    main()
