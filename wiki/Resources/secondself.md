---
id: 1d422d27-65da-40d5-bc28-f74b9d741f47
captured_at: '2026-07-27T07:13:00Z'
processed_at: '2026-08-11T14:01:39Z'
category: Resources
tags:
- secondself
- self-organizing ai
- knowledge graph
summary: SecondSelf is a self-organizing personal AI 'Second Brain' that turns captured
  unstructured information into a structured, auto-linked knowledge graph.
original_source: Architecture.md
---

# Architecture.md

# Architecture Specification: SecondSelf

SecondSelf is a self-organizing personal AI "Second Brain" designed to turn captured unstructured information (notes, files, and bookmarks) into a structured, auto-linked knowledge graph that can be navigated visually and queried using natural language retrieval-augmented generation (RAG).

This document outlines the complete architectural design, component specifications, data schemas, and execution workflows for the 4-week implementation roadmap.

---

## 1. System Overview

SecondSelf operates on a pipeline-oriented, file-based database model. Rather than relying on heavy external database engines, it uses local file systems (`raw/` and `wiki/` directories) and a serialized graph representation (`graph.json`) to store and index knowledge. This keeps the system lightweight, portable, and easily deployable.

### System Lineage Flow
```
[User Input] 
    │ (Note, Link, or File)
    ▼
┌──────────────────────────────┐
│  capture.py (Ingestion)      │ ──► Saves metadata + raw payload to raw/
└──────────────────────────────┘
    │
    ▼
┌──────────────────────────────┐
│  classify.py (PARA Indexer)  │ ──► LLM parses raw/ to category + tags + summary
└──────────────────────────────┘
    │
    ▼
┌──────────────────────────────┐
│  link.py (Similarity Engine)  │ ──► sentence-transformers local embeddings
└──────────────────────────────┘     Calculates similarity & auto-links notes
    │
    ▼
┌──────────────────────────────┐
│  build_graph.py (Indexer)    │ ──► Builds nodes and edges → graph.json
└──────────────────────────────┘
    │
    ├──────────────────────────┐
    ▼                          ▼
┌────────────────────────┐ ┌────────────────────────┐
│  app.py (Streamlit UI)  │ │  ask.py (RAG Oracle)   │
│  - Interactive Graph   │ │  - Embedding Search    │
│  - Search Interface    │ │  - Context Synthesis   │
└────────────────────────┘ └────────────────────────┘
```

---

## 2. Core Directory Structure

The repository structure organizes source files and user content folders as follows:

```
secondself/
├── raw/                         # Raw ingestion storage (.json payloads)
├── wiki/                        # PARA-organized Markdown files with frontmatter
│   ├── Projects/                # Active endeavors with deadlines/goals
│   ├── Areas/                   # Ongoing responsibilities (health, finance)
│   ├── Resources/               # Topics of interest, references, guides
│   └── Archives/                # Inactive items from Projects/Areas/Resources
├── capture.py                   # CLI tool to capture notes, URLs, or files
├── classify.py                  # LLM pipeline to categorize raw notes to wiki/
├── link.py                      # Embeddings generator & automatic link injector
├── build_graph.py               # Generates nodes and edges JSON for visualization
├── graph.json                   # Output serialized graph structure
├── ask.py                       # Retrieval-Augmented Generation (RAG) backend
├── app.py                       # Streamlit web interface with Graph and Q&A
├── requirements.txt             # Python dependencies
└── README.md                    # Setup and execution guide
```

---

## 3. Component Deep Dive

### 3.1 Ingestion Engine (`capture.py`)
This script acts as the entry point for all data. It accepts notes, URLs, or raw files, extracts relevant text, and generates a structured capture object stored as a JSON file in the `raw/` directory.

- **Inputs**: 
  - Text input (direct string capture)
  - URL (scraped and converted to Markdown/text representation)
  - File path (supports text, PDF, and image extraction where possible)
- **Metadata Enriched**: 
  - Unique ID (UUIDv4)
  - Timestamp (ISO 8601 UTC)
  - Source Type (`text` | `url` | `file`)
  - Original Source (raw string or file path)

#### Raw Capture Schema (`raw/<id>.json`)
```json
{
  "id": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6",
  "timestamp": "2026-07-23T17:44:11Z",
  "source_type": "url",
  "source_origin": "https://example.com/ai-ethics",
  "title": "Captured Article Title (Optional)",
  "raw_content": "The full scraped text content of the website or file contents..."
}
```

---

### 3.2 PARA & Metadata Classifier (`classify.py`)
Reads unprocessed JSON files from `raw/` and submits the content to a local LLM (via Ollama running a `llama3` model locally) to evaluate, categorize, summarize, and file the content into the `wiki/` directory structure.

- **Filing Framework**: PARA (Projects, Areas, Resources, Archives).
- **Output Target**: `wiki/<PARA-Category>/<safe-filename>.md`.
- **Markdown Format**: Markdown file starting with YAML frontmatter containing the categorization parameters, tags, and summary.

#### LLM Prompt Strategy (Structured JSON response)
```
System Prompt:
You are the PARA organization assistant. Classify the user input into:
- Projects (active tasks with an end date)
- Areas (ongoing commitments/roles without end dates)
- Resources (topics of interest, reference materials)
- Archives (old, completed, or inactive files)

Output exactly in this JSON format:
{
  "category": "Projects" | "Areas" | "Resources" | "Archives",
  "tags": ["tag1", "tag2"],
  "summary": "One line summary of the contents.",
  "filename": "snake_case_title"
}
```

#### Wiki File Output Format (`wiki/Resources/snake_case_title.md`)
```markdown
---
id: "f81d4fae-7dec-11d0-a765-00a0c91e6bf6"
captured_at: "2026-07-23T17:44:11Z"
processed_at: "2026-07-23T17:48:00Z"
category: "Resources"
tags: ["ai", "ethics", "technology"]
summary: "An analysis of ethical implications in modern AI models."
original_source: "https://example.com/ai-ethics"
---

# Captured Article Title

The full text content goes here...
```

---

### 3.3 Link Similarity Engine (`link.py`)
Computes mathematical representations (embeddings) of wiki files and automatically injects relationships between related notes.

- **Embeddings Model**: `all-MiniLM-L6-v2` (via `sentence-transformers` library), running locally. Produces 388-dimensional dense vectors.
- **Relationship Metric**: Cosine Similarity.
- **Auto-linking Logic**:
  1. For each file in `wiki/`, calculate the embeddings of the text (ignoring frontmatter metadata).
  2. Compute a pairwise similarity matrix.
  3. If similarity between Note A and Note B is above a predefined threshold (e.g., `cosine_similarity >= 0.45`):
     - Check if Note A already references Note B.
     - If not, append a WikiLink tag `[[Note B Filename]]` in a `# Related Notes` section at the bottom of Note A (and vice-versa for bi-directional linking).

---

### 3.4 Graph Generator (`build_graph.py`)
Traverses the directory structure in `wiki/` and generates the data model required for dynamic visual rendering.

- **Node Generation**: Every markdown file in the `wiki/` directory acts as a node. Node attributes include ID, Label (title), PARA Category (for color coding), Tags, and Summary.
- **Edge Generation**: Parsed from WikiLink patterns (`[[Link Target]]`) inside the markdown content.
- **Output**: Writes static coordinates/relationships list to `graph.json`.

#### Graph Schema (`graph.json`)
```json
{
  "nodes": [
    {
      "id": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6",
      "label": "AI Ethics",
      "category": "Resources",
      "summary": "An analysis of ethical implications in modern AI models.",
      "tags": ["ai", "ethics"]
    }
  ],
  "edges": [
    {
      "from": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6",
      "to": "88a1bcae-2dec-34da-c423-01c0d91d6bf3",
      "type": "auto-link"
    }
  ]
}
```

---

### 3.5 Retrieval-Augmented Oracle (`ask.py`)
A Q&A engine that queries the accumulated second brain using embedding searches combined with a language model to synthesize natural language responses.

```
                  ┌──────────────────────┐
 User Query ────► │ Embedding Comparison │
                  └──────────────────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │ Cosine Similarity    │ ◄─── Reads wiki/ embeddings
                  └──────────────────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │ Retrieve Top K Notes │
                  └──────────────────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │ Prompt Construction  │ (Context + Query)
                  └──────────────────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │ LLM (Local Ollama)   │
                  └──────────────────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │ Synthesized Response │
                  └──────────────────────┘
```

- **Query Phase**: Embedding of query is compared against the precomputed embeddings of the notes in `wiki/`.
- **Retrieval Phase**: Retrieves top $K$ (e.g., $K=3$) notes with the highest similarity score.
- **Generation Phase**: Formulates a prompt combining the contents of retrieved notes and the user query, submitting it to the LLM to generate an answer.
- **Attribution**: The output response lists references to the source files used to construct the answer (e.g., `Sources: [wiki/Resources/ai_ethics.md]`).

---

### 3.6 Frontend Portal (`app.py`)
An interactive Web Application built on Streamlit that acts as the dashboard for the entire system.

- **Interface Layout**:
  - **Capture Section**: Form to submit a text, link, or path to start the background ingestion pipeline instantly.
  - **Oracle Section**: Chat-like search interface that shows the user Q&A from `ask.py` alongside citations.
  - **Graph Visualization**: Embedded component displaying `graph.json` in real-time.
- **Graph Implementation**:
  - Leverages `vis-network` (via `streamlit.components.v1.html` rendering standard JS/CSS).
  - Nodes are styled dynamically:
    - **Projects**: Vibrant Blue
    - **Areas**: Emerald Green
    - **Resources**: Sunset Amber
    - **Archives**: Slate Gray
  - Dynamic physics: Force-directed layout letting users drag nodes, zoom in/out, and click to view popup information displaying the summary and tags.

---

## 4. System Interactions & Lifecycle

### 4.1 Ingestion Flow (End-to-End)
```mermaid
sequenceDiagram
    autonumber
    actor User
    participant CLI/Web as capture.py / Streamlit
    participant LLM as Llama 3 (Groq API)
    participant VectorDB as link.py (sentence-transformers)
    participant FS as File System (raw/ & wiki/)

    User->>CLI/Web: Capture (Text/URL/File)
    CLI/Web->>FS: Save raw metadata + payload to raw/
    FS-->>CLI/Web: Acknowledge save
    CLI/Web->>LLM: Send raw contents for classification
    LLM-->>CLI/Web: Return PARA category, tags, summary, filename
    CLI/Web->>FS: Create categorized Markdown file in wiki/
    CLI/Web->>VectorDB: Trigger similarity comparison
    VectorDB->>FS: Read existing wiki/*.md files
    VectorDB->>VectorDB: Compute embeddings and pairwise similarity
    VectorDB->>FS: Append [[WikiLink]] links to markdown files
    CLI/Web->>FS: Run build_graph.py to refresh graph.json
    CLI/Web-->>User: Visual Graph updated on dashboard
```

---

## 5. Technology Stack Decisions

| Layer | Technology | Rationale |
| :--- | :--- | :--- |
| **Language** | Python 3.10+ | Fast prototyping, excellent text-processing, and natural library support for ML/embeddings. |
| **Frontend Framework** | Streamlit | Lightweight, interactive UI elements with minimal boilerplate, ideal for local deployment. |
| **Embeddings** | `sentence-transformers` (Local) | Runs locally on CPU/GPU without cost or API rate limits, maintaining offline capabilities. |
| **LLM Inference** | Local Ollama Server (`llama3`) | Runs a local instance of Llama 3 (8B) completely offline with zero usage costs or API limits. |
| **Graph Visualization** | `vis-network` (JS) | Superior force-directed rendering directly in web containers with out-of-the-box zoom, drag, and node customization. |
| **Metadata DB** | Markdown YAML Frontmatter | Keeps notes entirely human-readable and compatible with standard editors (like Obsidian). |

## Related Notes

- [[Link Target]]
- [[Note B Filename]]
- [[WikiLink]]
- [[secondself]]
- [[secondself_implementation_plan]]
- [[week_2_autonomous_librarian_goals]]
