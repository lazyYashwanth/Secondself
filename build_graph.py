import argparse
import json
import os
import re
import sys

import yaml

WIKI_DIR = "wiki"
DEFAULT_OUTPUT = "graph.json"
WIKILINK_PATTERN = re.compile(r"\[\[([^\]]+)\]\]")
TITLE_PATTERN = re.compile(r"^#\s+(.+)$", re.MULTILINE)


def list_wiki_notes():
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


def note_link_name(path):
    return os.path.splitext(os.path.basename(path))[0]


def extract_title(body, link_name):
    match = TITLE_PATTERN.search(body)
    if match:
        return match.group(1).strip()
    return link_name.replace("_", " ").title()


def load_note(path):
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()

    frontmatter, body = split_frontmatter(text)
    link_name = note_link_name(path)
    node_id = str(frontmatter.get("id") or link_name)

    return {
        "path": path,
        "id": node_id,
        "link_name": link_name,
        "label": extract_title(body, link_name),
        "category": frontmatter.get("category", "Resources"),
        "summary": str(frontmatter.get("summary", "")).strip(),
        "tags": frontmatter.get("tags") or [],
        "body": body,
    }


def build_name_index(notes):
    index = {}
    for note in notes:
        index.setdefault(note["link_name"], []).append(note["id"])
    return index


def extract_edges(notes, name_index):
    seen = set()
    edges = []

    for note in notes:
        for match in WIKILINK_PATTERN.finditer(note["body"]):
            target_name = match.group(1).strip()
            target_ids = name_index.get(target_name, [])

            for target_id in target_ids:
                if target_id == note["id"]:
                    continue

                key = tuple(sorted((note["id"], target_id)))
                if key in seen:
                    continue

                seen.add(key)
                edges.append(
                    {
                        "from": note["id"],
                        "to": target_id,
                        "type": "auto-link",
                    }
                )

    return edges


def build_graph():
    note_paths = list_wiki_notes()
    if not note_paths:
        return {"nodes": [], "edges": []}

    notes = [load_note(path) for path in note_paths]
    name_index = build_name_index(notes)
    edges = extract_edges(notes, name_index)

    nodes = [
        {
            "id": note["id"],
            "label": note["label"],
            "category": note["category"],
            "summary": note["summary"],
            "tags": note["tags"],
        }
        for note in notes
    ]

    return {"nodes": nodes, "edges": edges}


def main():
    parser = argparse.ArgumentParser(description="SecondSelf Wiki Graph Builder")
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"Output JSON path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args()

    if not os.path.isdir(WIKI_DIR):
        print(f"Wiki directory '{WIKI_DIR}/' does not exist.", file=sys.stderr)
        sys.exit(1)

    graph = build_graph()
    if not graph["nodes"]:
        print("No markdown notes found in wiki/.")
        return

    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(graph, handle, ensure_ascii=False, indent=2)

    print(f"Wrote {len(graph['nodes'])} node(s) and {len(graph['edges'])} edge(s) to '{args.output}'.")
    print("View the graph: python -m http.server 8000")
    print("Then open: http://localhost:8000/graph_view.html")


if __name__ == "__main__":
    main()
