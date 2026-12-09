#!/usr/bin/env python3
"""Describe Your Cat in One Line.

One line, at most 200 characters, written to /output/entry.txt.
The cat is Mimi, a tabby with a white muzzle and chest.  Rather
than calling him cute, the line pins him down with behaviour only
his household would recognise: he supervises meals from a chair he
has claimed as his own, then sleeps on the warm laptop as if he
paid the rent.  Looks, crime and character in a single line.
"""

import os
import sys

# Who he is, and the markings that make him unmistakable.
IDENTITY = "Mimi, a tabby with a white muzzle and chest"
# The exact behaviour: meal supervision from the stolen chair.
BEHAVIOUR = "supervises every meal from the chair he stole"
# The closing crime: the laptop is a bed, rent is someone else's job.
CRIME = "then naps on the warm laptop like he pays rent"

MAX_CHARS = 200


def build_line() -> str:
    """Join identity, behaviour and crime into one line."""
    clauses = [IDENTITY.strip(), BEHAVIOUR.strip(), CRIME.strip()]
    line = ", ".join(clauses[:2]) + ", " + clauses[2]
    line = " ".join(line.split())
    if not line.endswith("."):
        line += "."
    return line


def audit(line: str) -> list[str]:
    """Check the gate limits and that the detail is specific."""
    problems: list[str] = []
    if not line.strip():
        problems.append("line is empty")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, cap {MAX_CHARS}")
    if "\n" in line:
        problems.append("line must be a single line")
    lowered = line.lower()
    for needle in ("tabby", "white muzzle", "chair", "laptop"):
        if needle not in lowered:
            problems.append(f"line lost its exact detail: {needle}")
    generic = ("cute", "adorable", "fluffy", "best cat", "sweet", "lovely")
    for word in generic:
        if word in lowered:
            problems.append(f"line leans on generic word {word}")
    return problems


def output_path() -> str:
    """Where the harness expects the entry text."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> int:
    line = build_line()
    problems = audit(line)
    if problems:
        for problem in problems:
            print(f"audit: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
