# GrammaArog 🌿
### AI-Powered Clinical Knowledge Navigator for Frontline Health Workers

> *Gramma (village) + Arogya (health) — bringing clinical knowledge to the last mile.*

Built for ASHA workers and ANMs who need instant, **cited** answers from NHM and ICMR guidelines — without hallucinations, without internet, without navigating 200-page PDFs during a field visit.

**Internship Project | 1M1B Program | SDG 3: Good Health & Well-Being**

---

## What It Does

GrammaArog is a **RAG (Retrieval-Augmented Generation)** chatbot. Instead of a general-purpose LLM that guesses answers, it retrieves information directly from official source documents and cites every response with a page number and document name.

```
User: What is the referral protocol for a mother with BP > 140?

GrammaArog: According to the NHM Maternal Health Guidelines (Page 47),
a blood pressure reading above 140/90 mmHg warrants immediate referral
to a PHC or higher facility. The ASHA worker should...

Source: nhm_maternal_health.pdf — Page 47
```

---

## Architecture

```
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
```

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
| UI | Streamlit |
| Evaluation | RAGAS (faithfulness + answer relevancy) |

---

## Project Structure

```
grammaarog/
├── data/                   # NHM / ICMR source PDFs
├── chroma_db/              # Auto-generated vector store (gitignored)
├── src/
│   ├── ingest.py           # Load + chunk documents
│   ├── embed.py            # Embed + store in ChromaDB
│   ├── query.py            # RAG chain with citation prompt
│   └── app.py              # Streamlit UI
├── eval/
│   ├── test_questions.json # 10-15 hand-curated Q&A pairs
│   └── evaluate.py         # RAGAS evaluation script
├── .env.example            # API key template
├── requirements.txt
└── README.md
```

---

## Setup & Installation

### 1. Clone and create environment

```bash
git clone https://github.com/YOUR_USERNAME/grammaarog.git
cd grammaarog
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your API key

```bash
cp .env.example .env
# Add your Gemini API key to .env
```

### 4. Add source documents

Place NHM / ICMR PDFs inside the `data/` folder. Recommended starting documents:
- NHM ASHA Training Module 6 & 7 (Maternal Health)
- ICMR Antenatal Care Guidelines
- LaQshya Labour Room Quality Initiative Guidelines

All are freely available at [nhm.gov.in](https://nhm.gov.in)

### 5. Ingest and embed

```bash
python src/ingest.py     # Chunks the PDFs
python src/embed.py      # Builds the vector store
```

### 6. Run the app

```bash
streamlit run src/app.py
```

### 7. Evaluate

```bash
python eval/evaluate.py
```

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

Target: Faithfulness > 0.85 on a 15-question hand-curated test set.

---

## Requirements

```
langchain
langchain-community
chromadb
sentence-transformers
streamlit
ragas
pypdf
google-generativeai
python-dotenv
```

---

## License

MIT License — open for educational and public health use.

---

*Built as part of the 1M1B Internship Program — AI for Sustainable Development.*
