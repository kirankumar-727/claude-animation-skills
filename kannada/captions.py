#!/usr/bin/env python3
"""Group Unicode Kannada word timings into readable caption beats."""
import argparse
import json
import re
from pathlib import Path

PUNCTUATION = re.compile(r"[.!?।॥,:;]$")

def group(words: list[dict], max_words: int, max_chars: int) -> list[list[dict]]:
    groups, current = [], []
    for item in words:
        current.append(item)
        text = " ".join(x["w"] for x in current)
        if len(current) >= max_words or len(text) >= max_chars or PUNCTUATION.search(item["w"]):
            groups.append(current)
            current = []
    if current:
        groups.append(current)
    return groups

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("timings", type=Path)
    p.add_argument("--max-words", type=int, default=4)
    p.add_argument("--max-chars", type=int, default=28)
    p.add_argument("--format", choices=["json", "js"], default="json")
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    words = json.loads(args.timings.read_text(encoding="utf-8"))
    captions = [{"start": round(g[0]["s"], 3), "end": round(g[-1]["e"] + 0.18, 3),
                 "text": " ".join(x["w"] for x in g)} for g in group(words, args.max_words, args.max_chars)]
    if args.format == "json":
        rendered = json.dumps(captions, ensure_ascii=False, indent=2) + "\n"
    else:
        rows = [f"  [{c['start']:.3f}, {json.dumps(c['text'], ensure_ascii=False)}, {c['end']:.3f}]" for c in captions]
        rendered = "export const CAPTIONS = [\n" + ",\n".join(rows) + "\n];\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(rendered, end="")

if __name__ == "__main__":
    main()
