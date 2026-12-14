"""Entry for the make.fun text bounty: one line to your boss you'd never send.

Writes the line to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR,
default /output), exactly as the brief asks: one line, at most 200 characters.
"""
import os
from pathlib import Path

TEXT = "Funny how it was 'my idea' when I pitched it, 'our idea' in the all-hands, and 'your mistake' in the postmortem — ownership really does travel downhill."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
