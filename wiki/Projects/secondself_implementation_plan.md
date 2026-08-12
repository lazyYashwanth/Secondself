---
id: 87be6d05-2bd0-4e4e-874c-d6e0f96e9b85
captured_at: '2026-07-27T07:13:16Z'
processed_at: '2026-08-11T14:03:38Z'
category: Projects
tags:
- implementation plan
- secondself
- personal ai knowledge brain
summary: Phase-wise execution of the SecondSelf personal AI knowledge brain, tailored
  entirely to a 100% free and local/open-source technology stack.
original_source: ImplementationPlan.md
---

# ImplementationPlan.md

# Implementation Plan: SecondSelf

This plan details the phase-wise execution of the SecondSelf personal AI knowledge brain, tailored entirely to a **100% free and local/open-source technology stack**.

---

## Technical Stack (Free/Local Options)

To ensure zero hosting or subscription costs, we will use the following libraries and API configurations:

| Component | Library/Service | Cost | Description / Rationale |
| :--- | :--- | :--- | :--- |
| **Backend & CLI** | Python 3.10+ | $0 | Standard runtime. |
| **Embeddings** | `sentence-transformers` (`all-MiniLM-L6-v2`) | $0 (Local) | Runs locally on CPU/GPU. No API keys or network calls required. |
| **LLM Inference** | **Local Ollama Server** (`llama3` model) | $0 (Local) | Local execution of Llama 3 (8B) model. Zero API keys, completely offline. |
| **Web UI** | **Streamlit** | $0 | Open-source Python library for UI prototyping. |
| **Graph View** | **vis-network** (JS/CSS) | $0 | Loaded from public JS CDNs (cdnjs/unpkg). |
| **File Parsing** | `beautifulsoup4` (HTML), `pypdf` (PDFs) | $0 (Local) | Local open-source Python text extraction libraries. |
| **Cloud Hosting** | **Streamlit Community Cloud** | $0 (Free) | Deploys directly from a public GitHub repository. |

---

## Configuration & Setup

> [!IMPORTANT]
> **Ollama Setup**: You must install [Ollama](https://ollama.com/) locally and download the Llama 3 model by running `ollama run llama3` in your terminal. Ensure the Ollama server is running locally (defaulting to `http://localhost:11434`). No API credentials are required.

---

## Open Questions

> [!WARNING]
> 1. **Default Source Formats**: Do you plan to capture PDF files primarily, or should we also support Word documents (`.docx`) and spreadsheets (`.xlsx`) in Week 1?
> 2. **Auto-Link Similarity Threshold**: The recommended default threshold for auto-linking related notes is a Cosine Similarity score of `0.45`. Should we expose this as a configurable slider in the Streamlit UI?

---

## Proposed Implementation Phases

---

### Phase 1: Ingestion & Storage Pipeline (Week 1)

**Goal**: Build a robust, single-command capture interface that takes any note, link, or file and saves it raw.

#### [NEW] [capture.py](file:///c:/Users/aruna/secoundself/capture.py)
A CLI script implementing command-line arguments to ingest inputs and store them as serialized JSON.
- **Features**:
  - Accept text note via `--note "text content"`.
  - Accept URL via `--url "https://..."`. Scrape text using `requests` and clean tags with `BeautifulSoup`.
  - Accept local file via `--file "path/to/file"`. Extract plaintext (using `pypdf` for `.pdf` files).
  - Automatically generate a unique UUID and a UTC ISO timestamp.
  - Save output to `raw/<uuid>.json`.

#### [NEW] Directory Setup
Verify the existence of the following directories:
- `raw/`
- `wiki/`

---

### Phase 2: Autonomous Librarian (Week 2)

**Goal**: Automatically classify raw files into PARA folders, extract metadata, and link related items using embeddings.

#### [NEW] [classify.py](file:///c:/Users/aruna/secoundself/classify.py)
- Read files inside `raw/`.
- Call local Ollama API (running `llama3`) utilizing structured JSON prompts to classify the content into: `Projects`, `Areas`, `Resources`, or `Archives`.
- Extract tags and a one-line summary.
- Format content as Markdown with YAML frontmatter, then write to `wiki/<Category>/<safe_filename>.md`.
- Move the processed raw item into a `raw/processed/` archive subdirectory or delete it.

#### [NEW] [link.py](file:///c:/Users/aruna/secoundself/link.py)
- Instantiate `sentence_transformers.SentenceTransformer('all-MiniLM-L6-v2')` locally.
- For each note in `wiki/`, generate embeddings from the Markdown body (excluding frontmatter).
- Compute pairwise Cosine Similarity.
- For relationships above `0.45`, append bi-directional WikiLinks (e.g., `[[relative_note_name]]`) at the bottom of both files.

---

### Phase 3: Interactive Cartographer (Week 3)

**Goal**: Represent notes as a node-edge database and build a responsive visual network.

#### [NEW] [build_graph.py](file:///c:/Users/aruna/secoundself/build_graph.py)
- Recursively crawl all directories under `wiki/`.
- Extract note filenames (nodes) and parse internal links matching `[[link]]` syntax (edges).
- Serialize network data as a single JSON payload (`graph.json`).

#### [NEW] [graph_view.html](file:///c:/Users/aruna/secoundself/graph_view.html) (or inline JS)
- Develop an HTML template containing `vis-network` layout logic.
- Nodes are color-coded based on their PARA categories. Hovering over a node displays the note summary and tags.

---

### Phase 4: RAG Oracle & Streamlit Portal (Week 4)

**Goal**: Create natural language Q&A search over your notes and package all components into a web application.

#### [NEW] [ask.py](file:///c:/Users/aruna/secoundself/ask.py)
- Implement search function:
  1. Generate embedding of the user's query using the local `sentence-transformers` model.
  2. Compute similarity against all `wiki/` document embeddings.
  3. Retrieve top $K$ (e.g. $K=3$) matching notes.
  4. Inject retrieved content as context into a synthesis prompt to local Ollama (`llama3`).
  5. Return synthesized response + list of referenced files.

#### [NEW] [app.py](file:///c:/Users/aruna/secoundself/app.py)
- High-quality Streamlit application containing:
  - Ingestion input (simulate capture interface via Web GUI).
  - Force-directed interactive graph visualization (rendered inside `streamlit.components.v1.html`).
  - Chat interface that communicates with `ask.py` for context-rich Q&A.
- Manage configuration settings (`.env` file) for keys and paths.

#### [NEW] [requirements.txt](file:///c:/Users/aruna/secoundself/requirements.txt)
Define project dependencies:
```txt
streamlit
sentence-transformers
beautifulsoup4
pypdf
requests
numpy
pyyaml
```

---

## Verification Plan

### Manual Verification
1. **Scraping test**: Test capture script with a target URL (e.g. Wikipedia article) and verify it converts properly to text in `raw/`.
2. **Classification test**: Run classification pipeline and check if documents correctly populate `wiki/Projects/`, `wiki/Areas/`, etc.
3. **Linkage validation**: Verify that two notes referencing identical topics (e.g. "Docker setups") get connected with `[[links]]` at the bottom of the files.
4. **Visual Graph verification**: Launch Streamlit locally (`streamlit run app.py`) and verify that node dragging, zoom, and category colors match specs.
5. **RAG check**: Input queries regarding notes (e.g., "what did I learn about AI ethics?") and ensure output synthesizes the answer with proper references.

## Related Notes

- [[link]]
- [[links]]
- [[relative_note_name]]
- [[secondself]]
