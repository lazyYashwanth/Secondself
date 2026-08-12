# SecondSelf — Project Report

**Personal AI Second Brain**  
*End-to-end knowledge capture, organization, linking, visualization, and RAG-based Q&A*

---

## 1. Executive Summary

**SecondSelf** is a locally hosted personal knowledge management system that turns scattered notes, URLs, and files into a structured, searchable, and visual "second brain." Unlike traditional note apps where information goes in but rarely comes back out, SecondSelf automatically organizes content, discovers relationships between notes, renders them as an interactive graph, and answers natural-language questions using **Retrieval-Augmented Generation (RAG)** over the user's own data.

The entire stack runs **100% free and local** — no paid API keys, no cloud LLM subscriptions.

| Metric | Value |
|---|---|
| Implementation phases completed | 4 / 4 |
| Python modules built | 7 (`capture`, `classify`, `link`, `build_graph`, `ask`, `app`, + HTML viewer) |
| Real captures processed | 13+ items |
| Wiki notes generated | 13+ markdown files |
| Auto-links created | 6 bidirectional relationships |
| Graph nodes / edges | 13 nodes, 6 edges |

---

## 2. Problem Statement

Most knowledge tools fail at **retrieval**:

- Notes pile up in folders nobody re-reads
- Bookmarks are saved but never revisited
- Manual tagging and linking never happens consistently
- Generic chatbots answer from the internet, not from *your* accumulated knowledge

**Goal:** Build a pipeline where the user captures anything once, and the system:

1. Stores it reliably
2. Classifies it automatically (PARA method)
3. Links related notes without manual effort
4. Visualizes the knowledge as an explorable graph
5. Answers questions in plain English using only the user's notes

---

## 3. System Architecture

```
[User Input: Note / URL / File]
            │
            ▼
    ┌───────────────┐
    │  capture.py   │  →  raw/<uuid>.json
    └───────────────┘
            │
            ▼
    ┌───────────────┐
    │  classify.py  │  →  Ollama (llama3) → PARA category + tags + summary
    └───────────────┘      →  wiki/<Category>/<note>.md
            │
            ▼
    ┌───────────────┐
    │   link.py     │  →  sentence-transformers embeddings
    └───────────────┘      →  cosine similarity → [[wikilinks]]
            │
            ▼
    ┌───────────────┐
    │ build_graph.py│  →  graph.json (nodes + edges)
    └───────────────┘
            │
            ▼
    ┌───────────────┐
    │ graph_view.html│ →  vis-network interactive graph
    │    app.py     │  →  Streamlit portal (Capture + Oracle + Graph)
    └───────────────┘
            │
            ▼
    ┌───────────────┐
    │    ask.py     │  →  RAG: embed query → retrieve top-K → Ollama synthesis
    └───────────────┘
```

### Design Principles

- **File-based storage** — no external database; portable and simple (`raw/` + `wiki/`)
- **Pipeline-oriented** — each phase is a standalone CLI script; outputs feed the next stage
- **Local-first** — Ollama for LLM inference, sentence-transformers for embeddings
- **Zero API cost** — no OpenAI, Groq, or paid cloud dependencies in the final build

---

## 4. Technology Stack

| Component | Technology | Rationale |
|---|---|---|
| Runtime | Python 3.10+ | Standard for ML/AI scripting and CLI tools |
| LLM inference | **Ollama** (`llama3`, 8B) | Free, offline, no API keys |
| Embeddings | **sentence-transformers** (`all-MiniLM-L6-v2`) | Local, fast, 384-dim dense vectors |
| Web UI | **Streamlit** | Rapid prototyping; embeds HTML/JS components |
| Graph visualization | **vis-network** (CDN) | Force-directed layout, hover tooltips, drag/zoom |
| File parsing | BeautifulSoup4, pypdf | URL scraping and PDF text extraction |
| Config | python-dotenv + `.env.example` | Environment-based settings without hardcoding |
| Organization framework | **PARA** | Projects, Areas, Resources, Archives |

---

## 5. What We Built (Phase by Phase)

### Phase 1 — The Archivist (`capture.py`)

**Objective:** Single-command ingestion for any input type.

**What it does:**
- Accepts `--note`, `--url`, or `--file` (PDF / plain text)
- Generates UUID + UTC timestamp for every capture
- Saves structured JSON to `raw/<uuid>.json`
- Scrapes URLs with BeautifulSoup; extracts PDF text with pypdf

**Example:**
```bash
python capture.py --url "https://en.wikipedia.org/wiki/As_We_May_Think"
python capture.py --note "Week 2 goals: classify with PARA, link with embeddings"
python capture.py --file "document.pdf"
```

**Deliverable:** 13+ real captures stored in `raw/` (later archived to `raw/processed/`).

---

### Phase 2 — The Librarian (`classify.py` + `link.py`)

#### 2.1 Auto-Classification (`classify.py`)

**Objective:** Turn raw JSON into organized markdown wiki pages.

**What it does:**
- Reads unprocessed files from `raw/`
- Sends content to **Ollama (llama3)** with a structured JSON prompt
- LLM returns: PARA category, tags, one-line summary, snake_case filename
- Writes markdown with **YAML frontmatter** to `wiki/<Category>/<filename>.md`
- Moves processed raw files to `raw/processed/`

**Output format:**
```markdown
---
id: "568dd525-a9a5-4794-a7c7-810ea2034d8a"
category: "Resources"
tags: ["memex", "vannevar bush"]
summary: "A 1945 essay anticipating hypertext and the memex."
---

# As We May Think - Wikipedia

[full content...]
```

**Results:** 13/13 captures classified — 4 Projects, 9 Resources.

#### 2.2 Auto-Linking (`link.py`)

**Objective:** Discover and inject relationships between notes automatically.

**What it does:**
- Loads `all-MiniLM-L6-v2` embedding model locally
- Embeds markdown body text (excluding frontmatter) for every wiki note
- Computes **pairwise cosine similarity**
- For pairs above threshold (0.45), appends bidirectional `[[wikilinks]]` under `## Related Notes`

**Example link discovered:**
- `as_we_may_think.md` ↔ `memex_article.md` (both about Vannevar Bush / memex)

**Results:** 6 files updated with related-note links.

---

### Phase 3 — The Cartographer (`build_graph.py` + `graph_view.html`)

**Objective:** Visualize the knowledge base as an interactive node-edge graph.

#### 3.1 Graph Builder (`build_graph.py`)

**What it does:**
- Recursively crawls `wiki/` for all `.md` files
- Extracts nodes: id, label, category, tags, summary (from frontmatter + H1 title)
- Parses `[[wikilink]]` patterns in note bodies to build edges
- Serializes to `graph.json`

#### 3.2 Graph Viewer (`graph_view.html`)

**What it does:**
- Renders `graph.json` using **vis-network** force-directed layout
- Color-codes nodes by PARA category:
  - Projects → Blue
  - Areas → Green
  - Resources → Amber
  - Archives → Gray
- Hover tooltips show summary and tags
- Supports drag, zoom, and keyboard navigation

**Results:** 13 nodes, 6 edges rendered successfully.

---

### Phase 4 — The Oracle (`ask.py` + `app.py`)

#### 4.1 RAG Engine (`ask.py`)

**Objective:** Answer questions using the user's own notes.

**Pipeline:**
1. Embed user query with sentence-transformers
2. Compare against all wiki note embeddings (cosine similarity)
3. Retrieve top-K notes (default K=3)
4. Inject retrieved excerpts into an Ollama synthesis prompt
5. Return answer + list of source file paths

**Example (verified):**
```
Query: "What is SecondSelf?"
Answer: [Synthesized from wiki notes about architecture and implementation plan]
Sources: wiki/Resources/secondself.md, wiki/Projects/secondself_implementation_plan.md, ...
```

#### 4.2 Streamlit Portal (`app.py`)

**Three-tab web application:**

| Tab | Feature |
|---|---|
| **Capture** | Web form for notes, URLs, and file uploads; auto-runs classify + link + graph refresh |
| **Oracle** | Chat interface wired to `ask.py` with source citations |
| **Graph** | Embedded vis-network graph rendered inline via `streamlit.components.v1.html` |

**Configuration:** Settings loaded from `.env` (paths, model names, top-K, link threshold).

---

## 6. Project Structure

```
secoundself/
├── capture.py          # Phase 1: CLI ingestion
├── classify.py         # Phase 2: PARA classification via Ollama
├── link.py             # Phase 2: Embedding-based auto-linking
├── build_graph.py      # Phase 3: Graph JSON generator
├── graph_view.html     # Phase 3: Standalone graph viewer
├── ask.py              # Phase 4: RAG Q&A engine
├── app.py              # Phase 4: Streamlit web portal
├── requirements.txt    # Python dependencies
├── .env.example        # Configuration template (no secrets)
├── .gitignore          # Excludes .venv, .env, __pycache__
├── raw/                # Raw captures (JSON)
│   └── processed/      # Archived after classification
├── wiki/               # Organized markdown notes (PARA folders)
│   ├── Projects/
│   ├── Areas/
│   ├── Resources/
│   └── Archives/
└── graph.json          # Serialized node-edge graph
```

---

## 7. Challenges Faced & How We Solved Them

### 7.1 Infrastructure & Setup

| Challenge | Impact | Solution |
|---|---|---|
| **Ollama not installed / no models pulled** | `classify.py` and `ask.py` failed with connection refused | Installed Ollama; pulled `llama3` (~4.7 GB download) |
| **Running commands inside Ollama chat (`>>>`) instead of PowerShell** | Streamlit never started; browser showed Error -102 (connection refused) | Use **two separate terminals**: one for `ollama run llama3`, one for `streamlit run app.py` |
| **Heavy dependency install** | `sentence-transformers` pulls PyTorch (~500MB+); first install took several minutes | Pre-installed in venv; documented one-time setup cost |

### 7.2 Classification & Linking

| Challenge | Impact | Solution |
|---|---|---|
| **`sys.exit()` on Ollama connection failure** | Entire batch aborted on first error instead of failing gracefully | Changed to raise `RuntimeError`; main loop catches and reports clearly |
| **Spurious wikilinks from documentation content** | Notes containing example syntax like `[[Link Target]]` and `[[relative_note_name]]` got linked incorrectly | Known limitation; future fix: filter links to only match existing note basenames |
| **Duplicate note names across PARA folders** | Two `secondself.md` files (Projects + Resources) caused ambiguous link resolution | Graph builder links to all matching basenames; documented as edge case |
| **LLM response parsing** | Ollama occasionally returned JSON wrapped in extra text | Added regex fallback to extract JSON object from response |

### 7.3 Visualization & UI

| Challenge | Impact | Solution |
|---|---|---|
| **Browser CORS blocks `fetch('graph.json')` from `file://`** | Graph viewer showed blank page when opened directly | Serve via local HTTP server: `python -m http.server 8000` |
| **Streamlit graph embedding** | Standalone HTML relied on external fetch | Embedded graph JSON inline in `app.py` via `components.html()` — no server needed inside Streamlit |

### 7.4 DevOps & Version Control

| Challenge | Impact | Solution |
|---|---|---|
| **Confusion between `.venv/.gitignore` and root `.gitignore`** | User thought venv gitignore was sufficient | Explained: root `.gitignore` must list `.venv/` to exclude entire virtualenv from repo |
| **PowerShell `Out-File` encoding error on paste** | `.gitignore` creation failed with invalid `-Encoding utf8\` | Used Cursor file creation or single-line `Set-Content` command instead |
| **LF vs CRLF warnings on `git add`** | Harmless warnings on Windows | Normal Git behavior; safe to ignore and proceed |

### 7.5 Design Decisions

| Decision | Why |
|---|---|
| **Local Ollama over Groq/cloud APIs** | Zero cost, offline capable, no API key management, no rate limits |
| **File-based storage over database** | Simplicity, portability, easy to inspect/debug, aligns with "personal brain" metaphor |
| **PARA over custom taxonomy** | Well-known productivity framework; LLM understands the categories reliably |
| **Cosine similarity threshold 0.45** | Balance between discovering real relationships and avoiding noise |
| **Separate CLI scripts vs monolith** | Each phase testable independently; pipeline composable |

---

## 8. Key Results & Demo Points

### Quantitative

- **13 captures** ingested from real personal data (URLs, notes, PDFs, project docs)
- **13 wiki notes** auto-classified into PARA folders
- **6 auto-links** discovered via embedding similarity
- **13-node / 6-edge** knowledge graph rendered interactively
- **RAG Q&A verified** — correctly answered "What is SecondSelf?" citing 3 source notes

### Qualitative

- End-to-end pipeline works: capture → classify → link → graph → ask
- No API keys or cloud dependencies required
- Entire system runnable on a single laptop

---

## 9. How to Run (Demo Script for Interviewer)

```powershell
# Terminal 1: Start Ollama
ollama run llama3

# Terminal 2: Project commands
cd c:\Users\aruna\secoundself
.\.venv\Scripts\activate

# Capture something new
python capture.py --note "Interview prep: explain RAG pipeline"

# Process it
python classify.py
python link.py
python build_graph.py

# Ask a question (CLI)
python ask.py "What did I learn about memex?"

# Launch full web portal
streamlit run app.py
# → http://localhost:8501
```

---

## 10. Interview Talking Points

### "What problem does this solve?"
> Traditional note apps are write-only — information goes in but never comes back out. SecondSelf is a self-organizing knowledge system that classifies, links, visualizes, and lets you query your own notes in natural language.

### "Why RAG instead of fine-tuning?"
> RAG retrieves relevant notes at query time and injects them as context into the LLM. This means answers are grounded in the user's actual data, sources are citeable, and we don't need to retrain the model when notes change.

### "Why local instead of cloud APIs?"
> Zero cost, full privacy (notes never leave the machine), no API key management, and works offline. Trade-off: slower inference and larger local disk footprint (llama3 is ~4.7 GB).

### "How does auto-linking work?"
> We embed every note's body text using `all-MiniLM-L6-v2`, compute pairwise cosine similarity, and for pairs above 0.45, inject bidirectional wikilinks. No manual tagging required.

### "What was the hardest part?"
> Integrating multiple local services (Ollama, sentence-transformers, Streamlit) that each have different startup requirements, and handling the operational gotchas (wrong terminal for commands, CORS for local HTML, LLM JSON parsing reliability).

### "What would you improve next?"
> - Filter spurious wikilinks to only match existing note names
> - Cache embeddings to avoid recomputing on every query
> - Deploy to Streamlit Community Cloud for public access
> - Add incremental processing (only classify new captures, not full batch)
> - Support `.docx` and `.xlsx` ingestion

---

## 11. Skills Demonstrated

- **Python** — CLI design, file I/O, subprocess orchestration, argparse
- **LLM integration** — Ollama API, structured JSON prompting, RAG pipeline design
- **NLP / ML** — Sentence embeddings, cosine similarity, top-K retrieval
- **Web development** — Streamlit UI, HTML/JS embedding, vis-network graph
- **System design** — Pipeline architecture, file-based data model, configuration management
- **DevOps** — Virtual environments, `.gitignore` hygiene, Git/GitHub workflow
- **Problem solving** — Debugging local service integration, CORS, cross-platform shell issues

---

## 12. Conclusion

SecondSelf demonstrates a complete **personal AI knowledge pipeline** — from raw capture to intelligent retrieval — built entirely with free, open-source, locally runnable tools. The project covers the full modern AI application stack: ingestion, LLM-based classification, embedding-based relationship discovery, graph visualization, and RAG-powered Q&A, all orchestrated through a unified Streamlit portal.

The system was validated on **real personal data** (not synthetic test cases), proving the pipeline works end-to-end on a developer's laptop with no cloud dependencies.

---

*Report generated: August 2026*  
*Project repository: `secoundself`*
