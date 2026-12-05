#!/usr/bin/env python3
"""
Simple batch summarizer example using xAI API.
Requires: pip install openai (xAI is OpenAI-compatible)
Set environment variable: export XAI_API_KEY="your-key-here"
"""

import os
import sys
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:
    print("Please install: pip install openai")
    sys.exit(1)

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

def summarize_text(text: str, max_tokens: int = 200) -> str:
    response = client.chat.completions.create(
        model="grok-3",  # or the latest available model
        messages=[
            {"role": "system", "content": "You are a concise summarizer. Summarize the following text in clear bullet points."},
            {"role": "user", "content": text[:8000]}  # simple truncation
        ],
        max_tokens=max_tokens,
        temperature=0.3,
    )
    return response.choices[0].message.content

def main():
    if len(sys.argv) < 2:
        print("Usage: python summarize_batch.py <folder_with_txt_files>")
        sys.exit(1)

    folder = Path(sys.argv[1])
    if not folder.exists():
        print(f"Folder not found: {folder}")
        sys.exit(1)

    output_dir = folder / "summaries"
    output_dir.mkdir(exist_ok=True)

    for file in folder.glob("*.txt"):
        print(f"Summarizing {file.name}...")
        text = file.read_text(encoding="utf-8", errors="ignore")
        summary = summarize_text(text)
        out_file = output_dir / f"{file.stem}_summary.md"
        out_file.write_text(f"# Summary of {file.name}\n\n{summary}\n", encoding="utf-8")
        print(f"  → saved to {out_file}")

if __name__ == "__main__":
    main()
