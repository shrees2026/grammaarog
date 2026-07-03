# GrammaArog 🌿
**AI-Powered Clinical Knowledge Navigator for Frontline Health Workers**

*Gramma (village) + Arogya (health) — bringing clinical knowledge to the last mile.*

Built for ASHA workers and ANMs who need instant, cited answers from NHM and ICMR guidelines — without hallucinations, without internet, without navigating 200-page PDFs during a field visit.

**Internship Project | 1M1B Program | SDG 3: Good Health & Well-Being**

---

## Current Status

Ingest and embed pipeline complete — 348 chunks from NHM ASHA PDF successfully processed and stored in ChromaDB. Query and generation layer functional with Gemini 1.5 Flash (free tier) — responses are accurate when within API rate limits. Full evaluation via RAGAS is planned once API constraints are resolved.

This is an active internship project, not a production deployment.

---

## What It Does

GrammaArog is a RAG (Retrieval-Augmented Generation) chatbot. Instead of a general-purpose LLM that guesses answers, it retrieves information directly from official source documents and cites every response with a page number and document name.

    User: What is the referral protocol for a mother with BP > 140?

    GrammaArog: According to the NHM Maternal Health Guidelines (Page 47),
    a blood pressure reading above 140/90 mmHg warrants immediate referral
    to a PHC or higher facility. The ASHA worker should...

    Source: nhm_maternal_health.pdf — Page 47

---

## Architecture

    PDF Documents (NHM / ICMR)
            │
            ▼
       [1] Ingest & Chunk          ← PyPDFLoader + RecursiveCharacterTextSplitter
            │
            ▼
       [2] Embed                   ← sentence-transformers/all-MiniLM-L6-v2
            │
            ▼
       [3] Vector Store            ← ChromaDB (local, persistent)
            │
            ▼
       [4] Query + Generate        ← Gemini 1.5 Flash / Ollama Mistral
            │
            ▼
       Cited Answer + Source Page

---

## Tech Stack

| Component | Tool |
|---|---|
| Language | Python 3.10+ |
| Document Loading | LangChain PyPDFLoader |
| Text Splitting | RecursiveCharacterTextSplitter |
| Embedding Model | all-MiniLM-L6-v2 (local, free) |
| Vector Store | ChromaDB |
| LLM | Gemini 1.5 Flash (free tier) |
| Evaluation | RAGAS (planned) |

---

## Why RAG Instead of a Plain LLM?

| | Plain LLM | GrammaArog |
|---|---|---|
| Hallucination risk | High | Low — grounded in source docs |
| Source citation | None | Page + document on every answer |
| Updateable knowledge | Requires retraining | Re-index new PDFs in minutes |
| Domain specificity | Generic | NHM / ICMR guidelines only |

---

## SDG Alignment

- **SDG 3.1** — Reduce maternal mortality by giving ASHA workers accurate, instant triage guidance
- **SDG 3.8** — Universal health coverage through frontline knowledge access
- **SDG 10** — Reducing rural-urban clinical delivery disparities

---

## Evaluation Metrics (RAGAS)

| Metric | What it measures |
|---|---|
| Faithfulness | Is the answer grounded in retrieved context? |
| Answer Relevancy | Does the answer actually address the question? |

Planned evaluation — target faithfulness > 0.85 on a 15-question hand-curated test set, pending API tier upgrade.

---

## Requirements

    langchain
    langchain-community
    chromadb
    sentence-transformers
    streamlit
    ragas
    pypdf
    google-generativeai
    python-dotenv

---

## License

MIT License — open for educational and public health use.

Built as part of the 1M1B Internship Program — AI for Sustainable Development.
