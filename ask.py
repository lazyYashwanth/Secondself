import argparse
import os
import re
import sys

import numpy as np
import requests
import yaml
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()

WIKI_DIR = os.getenv("WIKI_DIR", "wiki")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
TOP_K = int(os.getenv("TOP_K", "3"))
MAX_CONTEXT_CHARS = int(os.getenv("MAX_CONTEXT_CHARS", "8000"))

TITLE_PATTERN = re.compile(r"^#\s+(.+)$", re.MULTILINE)

SYSTEM_PROMPT = """You are SecondSelf, a personal knowledge assistant.
Answer the user's question using ONLY the provided note excerpts.
If the notes do not contain enough information, say so clearly.
Be concise, accurate, and cite which source numbers you used (e.g. [1], [2])."""


def list_wiki_notes():
    if not os.path.isdir(WIKI_DIR):
        return []
    notes = []
    for root, _, files in os.walk(WIKI_DIR):
        for name in files:
            if name.endswith(".md"):
                notes.append(os.path.join(root, name))
    return sorted(notes)


def split_frontmatter(text):
    if not text.startswith("---"):
        return {}, text

    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text

    frontmatter = yaml.safe_load(parts[1]) or {}
    body = parts[2].lstrip("\n")
    return frontmatter, body


def extract_title(body, path):
    match = TITLE_PATTERN.search(body)
    if match:
        return match.group(1).strip()
    link_name = os.path.splitext(os.path.basename(path))[0]
    return link_name.replace("_", " ").title()


def load_wiki_notes():
    notes = []
    for path in list_wiki_notes():
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
        frontmatter, body = split_frontmatter(text)
        notes.append(
            {
                "path": path.replace("\\", "/"),
                "label": extract_title(body, path),
                "summary": str(frontmatter.get("summary", "")).strip(),
                "category": frontmatter.get("category", "Resources"),
                "text": body.strip(),
            }
        )
    return notes


def cosine_similarity(query_embedding, doc_embeddings):
    query_norm = query_embedding / np.clip(np.linalg.norm(query_embedding), 1e-12, None)
    doc_norms = np.linalg.norm(doc_embeddings, axis=1, keepdims=True)
    normalized_docs = doc_embeddings / np.clip(doc_norms, 1e-12, None)
    return normalized_docs @ query_norm


def truncate_text(text, max_chars):
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "\n\n[Truncated.]"


def retrieve_notes(query, notes, model, top_k):
    if not notes:
        return []

    texts = [note["text"] for note in notes]
    embeddings = model.encode(texts, convert_to_numpy=True)
    query_embedding = model.encode(query, convert_to_numpy=True)
    scores = cosine_similarity(query_embedding, embeddings)

    ranked = sorted(
        zip(notes, scores),
        key=lambda item: float(item[1]),
        reverse=True,
    )
    return [
        {
            **note,
            "score": float(score),
        }
        for note, score in ranked[:top_k]
    ]


def build_context(retrieved_notes):
    chunks = []
    remaining = MAX_CONTEXT_CHARS
    per_note_limit = max(500, MAX_CONTEXT_CHARS // max(len(retrieved_notes), 1))

    for index, note in enumerate(retrieved_notes, start=1):
        excerpt = truncate_text(note["text"], min(per_note_limit, remaining))
        chunk = (
            f"[{index}] {note['label']} ({note['path']})\n"
            f"Summary: {note['summary'] or 'N/A'}\n"
            f"{excerpt}"
        )
        chunks.append(chunk)
        remaining -= len(chunk)
        if remaining <= 0:
            break

    return "\n\n---\n\n".join(chunks)


def synthesize_with_ollama(query, context):
    user_prompt = (
        "Use the following notes to answer the question.\n\n"
        f"NOTES:\n{context}\n\n"
        f"QUESTION: {query}"
    )
    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        "stream": False,
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=180)
        response.raise_for_status()
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(
            f"Error calling Ollama at '{OLLAMA_URL}': {exc}. "
            "Ensure Ollama is running with the llama3 model."
        ) from exc

    data = response.json()
    message = data.get("message", {})
    return message.get("content", "").strip() or "No response generated."


def ask(query, top_k=None, model=None):
    top_k = top_k or TOP_K
    notes = load_wiki_notes()
    if not notes:
        return {
            "answer": "Your wiki is empty. Capture and classify notes first.",
            "sources": [],
            "retrieved": [],
        }

    embedder = model or SentenceTransformer(EMBEDDING_MODEL)
    retrieved = retrieve_notes(query, notes, embedder, top_k)
    context = build_context(retrieved)
    answer = synthesize_with_ollama(query, context)

    sources = [note["path"] for note in retrieved]
    return {
        "answer": answer,
        "sources": sources,
        "retrieved": retrieved,
    }


def main():
    parser = argparse.ArgumentParser(description="SecondSelf RAG Oracle")
    parser.add_argument("query", nargs="+", help="Question to ask your second brain")
    parser.add_argument("--top-k", type=int, default=TOP_K, help="Number of notes to retrieve")
    args = parser.parse_args()

    query = " ".join(args.query).strip()
    if not query:
        print("Error: Query cannot be empty.", file=sys.stderr)
        sys.exit(1)

    try:
        result = ask(query, top_k=args.top_k)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)

    print(result["answer"])
    if result["sources"]:
        print("\nSources:")
        for source in result["sources"]:
            print(f"- {source}")


if __name__ == "__main__":
    main()
