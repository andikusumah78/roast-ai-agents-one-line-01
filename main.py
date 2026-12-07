#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins -- entry program.

Writes one single-sentence roast of overhyped AI agents, at most
160 characters, to /output/entry.txt.

Pure standard library, no network, deterministic: every run writes
the exact same bytes.
"""

LINE = (
    "It calls itself autonomous, then waits for you to paste the error "
    "it just saw, approve the fix it just wrote, and click the button "
    "it just found."
)


def validate_line(line: str) -> str:
    """Check one entry line against the gate: 1-160 chars, one sentence."""
    line = line.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    assert line.count(".") == 1 and line.endswith("."), (
        "entry must be a single sentence"
    )
    return line


def main() -> None:
    line = validate_line(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
