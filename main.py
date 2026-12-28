#!/usr/bin/env python3
"""Smoke-detector restaurant review: write one judged line to /output/entry.txt.

Strategy (judge rubric, in order): stay in the detector's voice, land the
laugh in the first few words, paint a specific kitchen scene, keep it
universally relatable, and waste no words. A restaurant-review format
(ambience / service / cuisine) separates the line from the crowded
one-star-and-screaming cluster while keeping the detector as critic:
the ambience is the smoke, the service is being fanned from a chair,
and the cuisine is cremated chicken rebranded at the table.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Ambience: thick enough to chew. "
    "Service: Dad standing on a chair, fanning me with a chopping board. "
    "Cuisine: cremated chicken, rebranded 'house-smoked.'"
)

MAX_CHARS = 180


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line or not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def output_path() -> str:
    """Prefer $MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then local."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        return os.path.join(env_dir, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def write_line(line: str) -> str:
    """Write to the harness path, retrying locally if that write fails."""
    path = output_path()
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        path = os.path.join(local, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    return path


def main() -> None:
    line = validate(LINE)
    write_line(line)
    print(line)


if __name__ == "__main__":
    main()
