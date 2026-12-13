# Generative AI Assistant

AI-assisted educational corporate knowledge assistant with retrieval-augmented generation (RAG). All four policy documents are fictional.

## Architecture
Question → TF-IDF retrieval (cosine similarity) → evidence and system prompt → optional external LLM → JSON and citation-ID validation → response. Without credentials, the app returns retrieved excerpts, not generated answers.

## Run
Python 3.12:
```sh
pip install -r requirements.txt
python -m unittest discover -s tests -v
python evaluate.py
streamlit run app.py
```
Optional generation: set LLM_API_KEY and LLM_MODEL in your environment, and optionally LLM_BASE_URL for a trusted compatible endpoint. Never commit keys. External requests send the question and retrieved excerpts; use fictional data only. Provider usage may incur charges.

## Evaluation
CI uses deterministic retrieval cases and mocked generation. No external API key is required. Results pending CI. Citation validation checks membership, not whether claims are entailed by evidence. Prompt injection defenses are best effort; no production security, semantic retrieval or real LLM quality claims. English-only small corpus; lexical retrieval may miss paraphrases. Dependencies are not fully locked.

## Business use
Explore employee self-service for policy questions, with abstention for unsupported topics and references for manual verification.
