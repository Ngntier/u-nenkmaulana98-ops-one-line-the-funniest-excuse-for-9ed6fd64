"""Emit one excuse for being late, exactly once, to the output directory."""

import os
from pathlib import Path


def assemble_excuse() -> str:
    # Built from beats so the setup lands before the small disaster does.
    beats = (
        "Sorry I'm late",
        "both my arms went down the same coat sleeve",
        "and I had to negotiate a peaceful exit",
    )
    return " — ".join((beats[0], ", ".join(beats[1:])))


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(assemble_excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
