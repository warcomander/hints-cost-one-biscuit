"""Write the one-line password excuse to the grader's entry file."""

import os
from pathlib import Path

ENTRY = "My daughter, six, changed it to a dinosaur I can't spell. She knows it. Hints cost one biscuit, answers cost two."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
