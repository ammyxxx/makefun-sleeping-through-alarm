# Half-asleep excuse, muttered, believable detail.
# Draft: I did not hear it is a confession, not an excuse.
import os
from pathlib import Path

LINE = "Thought it was a truck reversing in my dream... so I waited for it to finish parking."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
