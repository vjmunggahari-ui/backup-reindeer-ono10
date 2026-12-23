#!/usr/bin/env python3
"""Print the name of Santa's backup reindeer in one line.

Deterministic: always emits exactly the same single line, both to
stdout and to entry.txt inside the grader output directory
(MAKEFUN_OUTPUT_DIR, default /output). After writing, the file is
read back and verified byte-for-byte against the line.
"""

import os

LINE = (
    "Meet Plan Bambi, Santa's backup reindeer: 364 days on the bench, "
    "praying Rudolph's nose calls in sick."
)


def self_check(line: str) -> None:
    """Assert the entry is one short line within the 160-char gate."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, "entry must be 1 to 160 characters"
    assert line.strip() == line, "entry must not pad with whitespace"
    assert line.startswith("Meet Plan Bambi,"), "the name must land first"
    assert "Santa's backup reindeer" in line, "must name the backup reindeer"
    assert "364 days on the bench" in line, "the second-string wait"
    assert line.endswith("calls in sick."), "the punchline lands last"
    assert len(line.split()) <= 20, "one breath, every word earning it"


def write_entry(line: str) -> str:
    """Write the line to entry.txt in the output dir; return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return entry_path


def read_back_check(entry_path: str, line: str) -> None:
    """Read entry.txt back and assert it matches the line exactly."""
    with open(entry_path, "rb") as handle:
        raw = handle.read()
    expected = (line + "\n").encode("utf-8")
    assert raw == expected, "entry.txt read-back does not match the line"
    assert raw.count(b"\n") == 1, "entry.txt must contain exactly one line"
    assert 1 <= len(raw.decode("utf-8").strip()) <= 160, "outside gate"


def main() -> None:
    self_check(LINE)
    entry_path = write_entry(LINE)
    read_back_check(entry_path, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
