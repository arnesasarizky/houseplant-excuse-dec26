"""Write one sentence: a dead houseplant's excuse for dying on holiday watch."""

import os
from pathlib import Path

SENTENCE = (
    "I did my best wilt, but your neighbour watered the plastic fern "
    "for fourteen days, called me dramatic, and left me dead beside "
    "the healthiest fake in the flat."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
