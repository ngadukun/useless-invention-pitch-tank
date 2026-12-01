"""The Solar-Powered Torch — a useless-invention pitch.

A tiny program that writes the pitch to the output directory the
grader provides (MAKEFUN_OUTPUT_DIR, falling back to /output).
Stdlib only; deterministic; no network, no files besides entry.txt.
"""

import os

ENTRY = (
    "Meet the Solar-Powered Torch: a flashlight that only works in "
    "bright sunlight, so you will never be caught in the dark, unless "
    "it is actually dark. Yours for just $49.99. Batteries not "
    "included. Neither is the sun."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
