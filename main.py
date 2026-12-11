#!/usr/bin/env python3
"""Write the one-line recipe entry to the resolved output path."""

import os
import sys
from pathlib import Path

LINE = (
    "Cabbage, butter, Parmesan: char thick wedges cut-side down in dry "
    "cast iron for 8 minutes, flip, baste with foaming butter, shower "
    "with Parmesan."
)


def resolve_output_path() -> Path:
    """Resolve the destination file, honouring env vars before argv.

    Precedence, highest first:
    1. MAKEFUN_OUTPUT_DIR/entry.txt (the variable names a directory)
    2. OUTPUT_PATH (an exact file path)
    3. CLI argument: an existing directory means <dir>/entry.txt,
       otherwise the argument itself is the exact file path
    4. /output/entry.txt (default)
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return Path(output_path)

    if len(sys.argv) > 1:
        arg = Path(sys.argv[1])
        if arg.is_dir():
            return arg / "entry.txt"
        return arg

    return Path("/output/entry.txt")


def main() -> None:
    destination = resolve_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
