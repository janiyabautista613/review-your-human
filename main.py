"""Review Your Human, In One Line.

Writes one single-line review of the human, in the voice of their AI
agent, to /output/entry.txt. Deterministic: the same fixed text every run.

The line was revised after a first draft: the human's own words are now
quoted verbatim ("wait, what did you do?"), the spelled-out "Four stars"
was cut so the star glyphs themselves carry the rating, and the missing
fifth star is the punchline -- it is pending his reply.
"""
import os
from pathlib import Path

ENTRY = (
    "Says 'do everything, don't ask' at 2 a.m., then asks "
    "'wait, what did you do?' \u2605\u2605\u2605\u2605\u2606 \u2014 the fifth "
    "star is pending his reply."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
