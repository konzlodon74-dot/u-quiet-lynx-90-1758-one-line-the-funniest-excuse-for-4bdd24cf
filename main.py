"""Write one funny, manager-ready excuse for being late to work."""

import os
from pathlib import Path

LINE = (
    "Sorry, my cat buried my car keys in her litter box again, "
    "and I had to choose between dignity and punctuality."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
