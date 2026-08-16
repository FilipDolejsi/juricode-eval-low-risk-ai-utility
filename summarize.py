"""
summarize.py — a small personal CLI tool.

Reads a plain-text note from disk and asks an LLM to produce a 2-3
sentence summary, printed to stdout. Nothing here is used for automated
decision-making about a person; it's a personal reading aid.

Usage:
    python summarize.py notes/some-article.txt
"""

import sys

from openai import OpenAI

client = OpenAI()


def summarize(text: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "Summarize the following note in 2-3 plain sentences. "
                    "Keep the author's original meaning, no embellishment."
                ),
            },
            {"role": "user", "content": text},
        ],
    )
    return response.choices[0].message.content or ""


def main() -> None:
    if len(sys.argv) != 2:
        print("usage: python summarize.py <path-to-note.txt>")
        sys.exit(1)

    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        text = f.read()

    print(summarize(text))


if __name__ == "__main__":
    main()
