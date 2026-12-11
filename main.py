#!/usr/bin/env python3
"""A one-line joke about a phone dying at 1% battery.

The panic turns detective: every app is a suspect, fourteen of them
get closed, and one of them killed the battery. Writing that line to
entry.txt in the output directory, and printing it, is the whole job.
"""

import os

# 109 characters, one line, lands in one breath.
ENTRY = (
    "At 1%, every app is a suspect: I closed 14 of them like a "
    "detective who knows one of them killed the battery."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
