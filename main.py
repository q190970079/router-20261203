"""The Router's Alibi — one line in a WiFi router's voice.

Writes the router's excuse for dropping the connection at the worst
possible moment to /output/entry.txt.
"""

import os

LINE = (
    "I didn't drop your call — I was buffering my feelings. "
    "Even routers need a moment to reconnect with themselves."
)


def check_gate(line: str) -> None:
    """Mirror the sealed gate locally so a bad line fails here, not there.

    The gate accepts UTF-8 text of 1 to 140 characters that is not only
    white space; the entry must also stay a single line.
    """
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-140")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    # Write exact UTF-8 bytes (no trailing newline, no translation) so
    # every run produces a byte-identical entry file.
    with open("/output/entry.txt", "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
