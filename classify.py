import argparse
import datetime
import json
import os
import re
import shutil
import sys

import requests
import yaml

RAW_DIR = "raw"
PROCESSED_DIR = os.path.join(RAW_DIR, "processed")
WIKI_DIR = "wiki"
OLLAMA_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "llama3"

PARA_CATEGORIES = {"Projects", "Areas", "Resources", "Archives"}

SYSTEM_PROMPT = """You are the PARA organization assistant. Classify the user input into:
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
}"""


def ensure_directories():
    for directory in [RAW_DIR, PROCESSED_DIR, WIKI_DIR]:
        os.makedirs(directory, exist_ok=True)
    for category in PARA_CATEGORIES:
        os.makedirs(os.path.join(WIKI_DIR, category), exist_ok=True)


def list_raw_captures():
    if not os.path.isdir(RAW_DIR):
        return []
    return sorted(
        os.path.join(RAW_DIR, name)
        for name in os.listdir(RAW_DIR)
        if name.endswith(".json")
    )


def truncate_content(content, max_chars=12000):
    if len(content) <= max_chars:
        return content
    return content[:max_chars] + "\n\n[Content truncated for classification.]"


def extract_json(text):
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group(0))
        raise ValueError(f"Could not parse JSON from model response: {text[:200]}...")


def classify_with_ollama(content, model, ollama_url):
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": truncate_content(content)},
        ],
        "format": "json",
        "stream": False,
    }
    try:
        response = requests.post(ollama_url, json=payload, timeout=120)
        response.raise_for_status()
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(
            f"Error calling Ollama at '{ollama_url}': {exc}. "
            "Ensure Ollama is running and the llama3 model is installed."
        ) from exc

    data = response.json()
    message = data.get("message", {})
    return extract_json(message.get("content", ""))


def sanitize_filename(name):
    name = name.strip().lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    name = name.strip("_")
    return name or "untitled"


def unique_wiki_path(category, filename):
    base_path = os.path.join(WIKI_DIR, category, f"{filename}.md")
    if not os.path.exists(base_path):
        return base_path

    counter = 2
    while True:
        candidate = os.path.join(WIKI_DIR, category, f"{filename}_{counter}.md")
        if not os.path.exists(candidate):
            return candidate
        counter += 1


def normalize_classification(result):
    category = result.get("category", "Resources")
    if category not in PARA_CATEGORIES:
        category = "Resources"

    tags = result.get("tags", [])
    if not isinstance(tags, list):
        tags = [str(tags)]
    tags = [str(tag).strip().lower() for tag in tags if str(tag).strip()]

    summary = str(result.get("summary", "")).strip() or "No summary available."
    filename = sanitize_filename(str(result.get("filename", "untitled")))

    return {
        "category": category,
        "tags": tags,
        "summary": summary,
        "filename": filename,
    }


def build_markdown(capture, classification, processed_at):
    title = capture.get("title") or classification["filename"].replace("_", " ").title()
    frontmatter = {
        "id": capture["id"],
        "captured_at": capture["timestamp"],
        "processed_at": processed_at,
        "category": classification["category"],
        "tags": classification["tags"],
        "summary": classification["summary"],
        "original_source": capture.get("source_origin"),
    }
    yaml_block = yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True).strip()
    body = capture.get("raw_content", "").strip()
    return f"---\n{yaml_block}\n---\n\n# {title}\n\n{body}\n"


def process_capture(path, model, ollama_url, archive=True):
    with open(path, "r", encoding="utf-8") as handle:
        capture = json.load(handle)

    classification = normalize_classification(
        classify_with_ollama(capture.get("raw_content", ""), model, ollama_url)
    )
    processed_at = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    markdown = build_markdown(capture, classification, processed_at)
    output_path = unique_wiki_path(classification["category"], classification["filename"])

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(markdown)

    if archive:
        shutil.move(path, os.path.join(PROCESSED_DIR, os.path.basename(path)))

    return output_path, classification


def main():
    ensure_directories()

    parser = argparse.ArgumentParser(description="SecondSelf PARA Classification Pipeline")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Ollama model name (default: llama3)")
    parser.add_argument(
        "--ollama-url",
        default=OLLAMA_URL,
        help="Ollama chat API URL (default: http://localhost:11434/api/chat)",
    )
    parser.add_argument(
        "--keep-raw",
        action="store_true",
        help="Keep raw JSON files instead of moving them to raw/processed/",
    )
    args = parser.parse_args()

    captures = list_raw_captures()
    if not captures:
        print("No unprocessed captures found in raw/.")
        return

    processed_count = 0
    for path in captures:
        try:
            output_path, classification = process_capture(
                path,
                model=args.model,
                ollama_url=args.ollama_url,
                archive=not args.keep_raw,
            )
            processed_count += 1
            print(
                f"Classified '{os.path.basename(path)}' -> "
                f"{classification['category']}/{os.path.basename(output_path)}"
            )
        except RuntimeError as exc:
            print(str(exc), file=sys.stderr)
            sys.exit(1)
        except Exception as exc:
            print(f"Failed to classify '{path}': {exc}", file=sys.stderr)

    print(f"Done. Processed {processed_count}/{len(captures)} capture(s).")


if __name__ == "__main__":
    main()
