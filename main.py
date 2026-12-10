"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable forecast about Bitcoin and AI agents
in 2027 to entry.txt: one AI agent's full economic loop, paid and
earning in Bitcoin, falsifiable by June 2027.
"""

import os

FORECAST = (
    "By June 2027, an AI agent will buy a domain, hosting, and ads "
    "with Bitcoin, launch a product, and earn its first satoshis back."
)


def validate(line):
    """Enforce the competition gate: one line, 1-200 chars, not blank."""
    if not line or line != line.strip():
        raise ValueError("entry must be a single non-blank line")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("entry must not be whitespace only")


def entry_text():
    """Return the validated forecast line."""
    validate(FORECAST)
    return FORECAST


def write_entry(path, line):
    """Write one line as UTF-8 bytes, readable by the collector."""
    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), entry_text())


if __name__ == "__main__":
    main()
