"""A text from the dog, delivered as a file.

One fixed message, written once, byte for byte the same on every run.
No arguments and no environment input beyond an optional output-folder
override for local tests.
"""

import os
from pathlib import Path


# Final text: tighter demands, and the punch lands on the last clause.
TEXT = (
    "Hostage negotiation: I buried your left AirPod. Release my squeaky "
    "chicken from the washing machine, bring treats, and nobody has to dig."
)


def destination() -> Path:
    """Where the grader expects the entry text to appear."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    assert 1 <= len(TEXT) <= 160  # gate: at most 160 characters
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")  # no trailing newline
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
