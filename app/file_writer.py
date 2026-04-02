"""
file_writer.py
Saves processing results to flat files:
- output/actions.json  (structured JSON)
- output/summary.txt   (plain-text summary)
"""

import json
import os


OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output")


def ensure_output_dir():
    """Create the output directory if it doesn't exist."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def save_json(data: dict, filename: str = "actions.json") -> str:
    """Save data as a JSON file. Returns the file path."""
    ensure_output_dir()
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return filepath


def save_summary(summary_text: str, filename: str = "summary.txt") -> str:
    """Save the summary as a plain text file. Returns the file path."""
    ensure_output_dir()
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(summary_text)
    return filepath
