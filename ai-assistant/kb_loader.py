"""Reads the knowledge base files in kb/ into a list of entries (used by the improved assistant)."""
import glob
from pathlib import Path

KB_DIR = Path(__file__).resolve().parent / "kb"


def parse_entry(raw_text, source="entry"):
    """Each file has 3 lines:  id: ...   topic: ...   text: ..."""
    entry = {}
    for line in raw_text.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            if key.strip() in ("id", "topic", "text"):
                entry[key.strip()] = value.strip()
    missing = {"id", "topic", "text"} - entry.keys()
    if missing:
        raise ValueError(f"{source} is missing fields: {sorted(missing)}")
    return entry


def load_entries(kb_dir=KB_DIR):
    entries = []
    for path in sorted(glob.glob(str(Path(kb_dir) / "*.txt"))):
        with open(path, encoding="utf-8") as f:
            entries.append(parse_entry(f.read(), source=path))
    return entries


def format_entry(entry):
    """Same layout as the files, so baseline and improved versions show the LLM the same format."""
    return f"id: {entry['id']}\ntopic: {entry['topic']}\ntext: {entry['text']}\n"
