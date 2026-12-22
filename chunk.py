import json
import re
from pathlib import Path

DATA_DIR = Path("data")
MAX_WORDS = 400  # sections longer than this get split at paragraph breaks


def split_by_headings(text):
    """Split markdown into (heading path, body) pairs, e.g. 'Article 5 > Exceptions'."""
    sections, stack, lines = [], [], []

    def flush():
        body = "\n".join(lines).strip()
        if body:
            path = " > ".join(title for _, title in stack) or "(no heading)"
            sections.append((path, body))

    for line in text.splitlines():
        match = re.match(r"^(#{1,6})\s+(.*)", line)
        if match:
            flush()
            lines.clear()
            level = len(match.group(1))
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, match.group(2).strip()))
        else:
            lines.append(line)
    flush()
    return sections


def split_long(body, max_words=MAX_WORDS):
    """Break an over-long section into pieces at paragraph boundaries."""
    pieces, current, count = [], [], 0
    for para in re.split(r"\n\s*\n", body):
        words = len(para.split())
        if current and count + words > max_words:
            pieces.append("\n\n".join(current))
            current, count = [], 0
        current.append(para)
        count += words
    if current:
        pieces.append("\n\n".join(current))
    return pieces


def main():
    chunks = []
    for path in sorted(DATA_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        for heading, body in split_by_headings(text):
            for piece in split_long(body):
                chunks.append({
                    "file": path.name,
                    "heading": heading,
                    "text": piece,
                    "words": len(piece.split()),
                })

    for path in sorted(DATA_DIR.glob("*.md")):
        sizes = [c["words"] for c in chunks if c["file"] == path.name]
        if not sizes:
            print(f"{path.name}: NO CHUNKS (check headings)")
            continue
        print(f"{path.name}: {len(sizes)} chunks, "
              f"words min {min(sizes)} / avg {sum(sizes) // len(sizes)} / max {max(sizes)}")

    print("\nShortest chunks:")
    for c in sorted(chunks, key=lambda c: c["words"])[:5]:
        print(f"  {c['words']:>4} words  {c['file']}  |  {c['heading']}")

    print("\nLongest chunks:")
    for c in sorted(chunks, key=lambda c: -c["words"])[:5]:
        print(f"  {c['words']:>4} words  {c['file']}  |  {c['heading']}")

    Path("chunks.json").write_text(json.dumps(chunks, indent=2), encoding="utf-8")
    print(f"\nTotal: {len(chunks)} chunks saved to chunks.json")


if __name__ == "__main__":
    main()