import argparse
import datetime
import json
import os
import sys
import uuid
import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

# Ensure necessary storage directories exist
RAW_DIR = "raw"
WIKI_DIR = "wiki"

def ensure_directories():
    """Ensure that the raw/ and wiki/ directories exist."""
    for directory in [RAW_DIR, WIKI_DIR]:
        if not os.path.exists(directory):
            os.makedirs(directory)

def clean_html(html_content):
    """Strip HTML tags and scripts/styles, returning clean plaintext."""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Get the title of the HTML page
    title = soup.title.string.strip() if soup.title and soup.title.string else None
    
    # Remove script, style, head, and other non-content tags
    for element in soup(["script", "style", "head", "title", "meta", "[document]"]):
        element.decompose()
        
    # Extract text content
    text = soup.get_text()
    
    # Clean whitespace and empty lines
    lines = (line.strip() for line in text.splitlines())
    chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
    cleaned_text = '\n'.join(chunk for chunk in chunks if chunk)
    
    return title, cleaned_text

def capture_url(url):
    """Fetch URL and return title and cleaned text content."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL '{url}': {e}", file=sys.stderr)
        sys.exit(1)
        
    title, text = clean_html(response.text)
    # If no title was extracted, use a placeholder or None
    if not title:
        title = url.split("//")[-1].split("/")[0] # domain name fallback
    return title, text

def capture_file(file_path):
    """Extract plaintext from a local file. Uses pypdf for .pdf files."""
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' does not exist.", file=sys.stderr)
        sys.exit(1)
        
    title = os.path.basename(file_path)
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == ".pdf":
        try:
            reader = PdfReader(file_path)
            text_list = []
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text_list.append(page_text)
            
            content = "\n".join(text_list)
            if not content.strip():
                print(f"Warning: PDF file '{file_path}' seems to have no extractable text.", file=sys.stderr)
            return title, content
        except Exception as e:
            print(f"Error reading PDF file '{file_path}': {e}", file=sys.stderr)
            sys.exit(1)
    else:
        # Assume plain text file
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            return title, content
        except Exception as e:
            print(f"Error reading file '{file_path}': {e}", file=sys.stderr)
            sys.exit(1)

def main():
    ensure_directories()
    
    parser = argparse.ArgumentParser(description="SecondSelf Capture Ingestion CLI")
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--note", type=str, help="Capture a raw text note.")
    group.add_argument("--url", type=str, help="Capture content scraped from a URL.")
    group.add_argument("--file", type=str, help="Capture content from a local file (.pdf or plain text).")
    
    args = parser.parse_args()
    
    # Determine input type and fetch details
    if args.note:
        source_type = "text"
        source_origin = "cli"
        title = None
        raw_content = args.note.strip()
    elif args.url:
        source_type = "url"
        source_origin = args.url
        title, raw_content = capture_url(args.url)
    elif args.file:
        source_type = "file"
        source_origin = args.file
        title, raw_content = capture_file(args.file)
    else:
        print("Error: Unknown input type.", file=sys.stderr)
        sys.exit(1)
        
    # Generate metadata
    capture_id = str(uuid.uuid4())
    timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    
    payload = {
        "id": capture_id,
        "timestamp": timestamp,
        "source_type": source_type,
        "source_origin": source_origin,
        "title": title,
        "raw_content": raw_content
    }
    
    # Save payload to raw/<uuid>.json
    output_path = os.path.join(RAW_DIR, f"{capture_id}.json")
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        print(f"Success: Content captured and saved to '{output_path}'")
        print(f"ID: {capture_id}")
    except Exception as e:
        print(f"Error saving captured content to '{output_path}': {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
