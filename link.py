import argparse
import os
import re
import sys

import numpy as np
import yaml
from sentence_transformers import SentenceTransformer

WIKI_DIR = "wiki"
DEFAULT_MODEL = "all-MiniLM-L6-v2"
DEFAULT_THRESHOLD = 0.45
RELATED_SECTION = "## Related Notes"
WIKILINK_PATTERN = re.compile(r"\[\[([^\]]+)\]\]")


def list_wiki_notes():
    notes = []
    for root, _, files in os.walk(WIKI_DIR):
        for name in files:
            if name.endswith(".md"):
                path = os.path.join(root, name)
                notes.append(path)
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


def note_link_name(path):
    return os.path.splitext(os.path.basename(path))[0]


def strip_related_section(body):
    if RELATED_SECTION not in body:
        return body.rstrip() + "\n"

    before, _, _ = body.partition(RELATED_SECTION)
    return before.rstrip() + "\n"


def existing_links(body):
    return set(match.group(1) for match in WIKILINK_PATTERN.finditer(body))


def append_related_links(body, link_names):
    body = strip_related_section(body)
    if not link_names:
        return body

    lines = [RELATED_SECTION, ""]
    for name in sorted(link_names):
        lines.append(f"- [[{name}]]")
    lines.append("")
    return body.rstrip() + "\n\n" + "\n".join(lines)


def load_note(path):
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    frontmatter, body = split_frontmatter(text)
    return {
        "path": path,
        "frontmatter": frontmatter,
        "body": body,
        "link_name": note_link_name(path),
        "embedding_text": body.strip(),
    }


def cosine_similarity_matrix(embeddings):
    norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
    normalized = embeddings / np.clip(norms, 1e-12, None)
    return normalized @ normalized.T


def compute_links(notes, threshold):
    if len(notes) < 2:
        return {}

    model = SentenceTransformer(DEFAULT_MODEL)
    texts = [note["embedding_text"] for note in notes]
    embeddings = model.encode(texts, convert_to_numpy=True)

    similarity = cosine_similarity_matrix(embeddings)
    pending_links = {note["path"]: set(existing_links(note["body"])) for note in notes}

    for i in range(len(notes)):
        for j in range(i + 1, len(notes)):
            score = float(similarity[i, j])
            if score < threshold:
                continue

            note_a = notes[i]
            note_b = notes[j]
            pending_links[note_a["path"]].add(note_b["link_name"])
            pending_links[note_b["path"]].add(note_a["link_name"])

    return pending_links


def write_note(path, frontmatter, body):
    yaml_block = yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True).strip()
    content = f"---\n{yaml_block}\n---\n\n{body.lstrip()}"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)


def main():
    parser = argparse.ArgumentParser(description="SecondSelf Embedding Auto-Linker")
    parser.add_argument(
        "--threshold",
        type=float,
        default=DEFAULT_THRESHOLD,
        help=f"Cosine similarity threshold for auto-linking (default: {DEFAULT_THRESHOLD})",
    )
    args = parser.parse_args()

    if not os.path.isdir(WIKI_DIR):
        print(f"Wiki directory '{WIKI_DIR}/' does not exist.", file=sys.stderr)
        sys.exit(1)

    note_paths = list_wiki_notes()
    if not note_paths:
        print("No markdown notes found in wiki/.")
        return

    notes = [load_note(path) for path in note_paths]
    pending_links = compute_links(notes, args.threshold)

    updated = 0
    for note in notes:
        new_body = append_related_links(note["body"], pending_links[note["path"]])
        if new_body != note["body"]:
            write_note(note["path"], note["frontmatter"], new_body)
            updated += 1

    print(f"Scanned {len(notes)} note(s). Updated {updated} file(s) with related links.")


if __name__ == "__main__":
    main()
