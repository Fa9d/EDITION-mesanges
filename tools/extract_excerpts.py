import os
import json
import re
from pathlib import Path

try:
    from docx import Document
except Exception as e:
    print("python-docx not found. Install with: pip install python-docx")
    raise

# Config
KEYWORDS = [
    "Autochtones", "Autochtone", "Premières Nations", "Premiere Nation",
    "First Nations", "territoire", "territorial", "traité", "traites", "traitement",
    "Québec", "Quebec", "Cessna",
]
MAX_SNIPPET_CHARS = 250
OUT_PATH = Path("site/excerpts.json")
DOCX_GLOB = ["LES MÉSANGES-*.docx", "*.docx"]


def contains_keyword(text):
    t = text.lower()
    for k in KEYWORDS:
        if k.lower() in t:
            return True
    return False


def snippet_text(text):
    s = ' '.join(text.split())  # normalize whitespace
    if len(s) <= MAX_SNIPPET_CHARS:
        return s
    return s[:MAX_SNIPPET_CHARS-3].rstrip() + "..."


def extract_from_docx(path: Path, source_id_base: str):
    doc = Document(path)
    excerpts = []
    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        if not text:
            continue
        if contains_keyword(text):
            s = snippet_text(text)
            excerpts.append({
                "id": f"{source_id_base}-{i}",
                "source_file": str(path.as_posix()),
                "paragraph_index": i,
                "snippet": s
            })
    return excerpts


def main():
    repo_root = Path('.')
    docx_files = []
    for pattern in DOCX_GLOB:
        docx_files.extend(list(repo_root.glob(pattern)))

    # dedupe and sort
    docx_files = sorted(set(docx_files))

    all_excerpts = []
    for idx, path in enumerate(docx_files, start=1):
        try:
            ex = extract_from_docx(path, f"doc{idx}")
            all_excerpts.extend(ex)
        except Exception as e:
            print(f"Failed to process {path}: {e}")

    # Optional: deduplicate by snippet
    seen = set()
    unique = []
    for e in all_excerpts:
        key = e['snippet']
        if key in seen:
            continue
        seen.add(key)
        unique.append(e)

    # Limit results to reasonable number
    unique = unique[:200]

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open('w', encoding='utf-8') as f:
        json.dump({"excerpts": unique}, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(unique)} excerpts to {OUT_PATH}")


if __name__ == '__main__':
    main()
