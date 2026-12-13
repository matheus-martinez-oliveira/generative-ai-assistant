# Architecture

```mermaid
flowchart TD
 A[Streamlit question] --> B[Input validation and pattern filter]
 B --> C[TF-IDF retrieval]
 D[Fictional Markdown corpus] --> C
 C --> E[Evidence filter]
 E --> F{Relevant evidence?}
 F -->|No| G[Abstain]
 F -->|Yes| H{External generation enabled?}
 H -->|No| I[Extractive response]
 H -->|Yes| J[External LLM API]
 J --> K[JSON and citation validation]
 K --> L[Response or error]
```

External API is a trust boundary. Pattern filtering is bypassable; valid citation IDs do not prove factual grounding. No tools or privileged actions are exposed to the LLM.
