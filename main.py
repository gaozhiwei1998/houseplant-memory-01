"""Entry for make.fun competition u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.

Writes one passive-aggressive houseplant note line to /output/entry.txt (gate: 160 characters).

Why this line: polite on the surface, cutting underneath. No rush
is what people say when the rush already happened. Keeping the
receipt from August gives the plant a long, specific memory.
Photosynthesizing a grudge into a personality is the one image
that could only belong to a houseplant. The note never explains
itself and never raises its voice. That restraint is the sting.
"""
import os

LINE = "No rush on the water. I have kept the receipt from August, and I am photosynthesizing it into a personality."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 160:
        raise ValueError("entry line is over the 160-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
