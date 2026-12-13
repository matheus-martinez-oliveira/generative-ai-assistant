import os
from pathlib import Path
import streamlit as st
from assistant import KnowledgeBase, answer, api_generate

st.title("Corporate Knowledge Assistant")
st.caption("Fictional policies • Educational RAG demonstration")
@st.cache_resource
def load():
    return KnowledgeBase(Path(__file__).parent / "knowledge")

enabled = bool(os.getenv("LLM_API_KEY") and os.getenv("LLM_MODEL"))
use_llm = st.checkbox("Use external LLM (question and retrieved excerpts are sent to configured provider)", disabled=not enabled)
question = st.text_input("Ask about leave, security, expenses or remote work", max_chars=1000)
if st.button("Ask") and question.strip():
    try:
        result = answer(question, load(), api_generate if use_llm else None)
        st.text(result["answer"])
        st.caption("Mode: "+result["mode"])
        for citation in result["citations"]:
            st.text(citation)
    except Exception:
        st.error("Unable to produce a validated answer. Check configuration or retry.")
