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
CI uses deterministic retrieval cases and mocked generation. No external API key is required. [![CI](https://github.com/matheus-martinez-oliveira/generative-ai-assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/matheus-martinez-oliveira/generative-ai-assistant/actions/workflows/ci.yml)

[Initial verified run](https://github.com/matheus-martinez-oliveira/generative-ai-assistant/actions/runs/49049918814): 6/6 unit tests, 4/4 answerable retrieval cases and 2/2 out-of-domain abstentions. [Published results](docs/evaluation.json). This is a small authored evaluation, not a general accuracy estimate. Seven additional regression tests cover direct and indirect injection patterns, malformed input, empty and oversized responses, and missing or unretrieved citations; all 13 tests passed in [verified run #5](https://github.com/matheus-martinez-oliveira/generative-ai-assistant/actions/runs/49050573654). Citation validation checks membership, not whether claims are entailed by evidence. Prompt injection defenses are best effort; no production security, semantic retrieval or real LLM quality claims. English-only small corpus; lexical retrieval may miss paraphrases. All 39 installed packages are version-pinned from the initial Linux CI run; Python 3.12.16 is pinned in CI. Package hashes and runner image are not pinned.

## Business use
Explore employee self-service for policy questions, with abstention for unsupported topics and references for manual verification.

## Architecture diagram

[Architecture and trust boundaries](docs/architecture.md).

Pattern filtering is heuristic and bypassable. No live LLM evaluation or visual UI inspection has been performed.
