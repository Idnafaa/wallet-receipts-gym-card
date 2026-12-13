"""One-line review, as told by a very tired wallet.

The whole program does one small job: drop a single sentence
into entry.txt inside whichever output directory the runner
points us at, then exit quietly.
"""

import os
from pathlib import Path


# The review itself. Kept as one literal so it stays intact.
REVIEW = (
    "★☆☆☆☆ He opens me at 2 a.m. for limited-edition nothing, "
    "then blames me in the morning. I used to hold emergency cash. "
    "Now I hold receipts and a gym card from March."
)


def pick_output_dir() -> Path:
    """Resolve the output folder, most specific setting first."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def emit_review() -> None:
    """Write the sentence to entry.txt, creating the folder if needed."""
    folder = pick_output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    # One line, UTF-8, trailing newline is fine for the gate.
    target.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_review()
