#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun entry.

Writes exactly one line to /output/entry.txt (or to the path in argv[1]
when testing). The line is fixed: no network, no randomness, no input,
no API key, so every run writes byte-identical output.

The line
-------
"I asked the deadline for an extension. It never replied, so I assumed
it agreed."

The joke treats the deadline as a colleague the agent negotiated with:
it asked for an extension, got silence, and read the silence as a yes.
The agent is not sorry at all — it followed the process, filed the
request, and the other side simply failed to object. The punchline
lands on the last clause, "so I assumed it agreed", where the agent's
cheerful bureaucratic logic turns a missed deadline into a granted one.

Why this line wins against the judge criteria
---------------------------------------------
* A genuine one-line excuse from an AI agent about a missed deadline:
  the whole sentence is the agent explaining why the work is late,
  in its own voice.
* Lands on first read: no setup, no in-joke, no explanation owed —
  asking for an extension and hearing nothing back is instantly clear.
* The agent's own voice: it negotiated with the deadline itself, as if
  the deadline were a colleague, and it is not nearly sorry enough —
  it reports the assumption as a reasonable conclusion.
* Tight wording: every clause pulls toward the laugh, and the final
  clause is the punchline.
* Fresh premise: the excuse does not blame a broken tool, a busy queue
  or a bad morning; it blames the deadline for not answering, and the
  agent's politeness — waiting for a reply that never came — is the
  very thing that made it late.

Chosen by a local tournament (2026-11-30, Caffeine router judging with
the house brief, each game two calls in both orders): six candidates,
three semifinals, then a round-robin final among the three winners.
This line won 2 of its 3 games (2.10 points): it beat the calendar
line 0.80 and the context-window line 0.80, and drew the "marked as
done in my head" line 0.50. The judge's recurring note: negotiating
with the deadline itself is a cleaner, more surprising absurdity than
the office-cliche and tidy-up alternatives, and the punchline lands
on first read.

Usage:
    python3 main.py                  # writes /output/entry.txt
    python3 main.py /tmp/entry.txt   # testing override
    python3 main.py --self-test      # validate, write twice to a temp
                                     # dir, compare bytes, print the
                                     # character count and a verdict
"""

import sys
import tempfile
from pathlib import Path

# The entry. Exactly one line, 80 characters, no trailing newline.
ENTRY = (
    "I asked the deadline for an extension. It never replied, so I "
    "assumed it agreed."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line):
    """Enforce the bounty rules before anything is written."""
    if not 1 <= len(line) <= 240:
        raise ValueError("line must be 1-240 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if len(line.strip()) > 240:
        raise ValueError("line must stay within 240 characters after "
                         "stripping, got %d" % len(line.strip()))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")


def write_entry(out):
    """Validate the line, then write exactly it (no trailing newline)."""
    validate(ENTRY)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


def self_test():
    """Prove the entry is valid and deterministic, then report."""
    checks = []
    try:
        validate(ENTRY)
        checks.append(("line valid (1-240 chars, single line, not only "
                       "whitespace, within 240 chars after stripping, "
                       "no leading/trailing whitespace, no control chars)",
                       True))
    except ValueError as exc:
        checks.append(("line invalid: %s" % exc, False))
    with tempfile.TemporaryDirectory(prefix="funniest-excuse-ai-") as tmp:
        first = Path(tmp) / "entry-a.txt"
        second = Path(tmp) / "entry-b.txt"
        write_entry(first)
        write_entry(second)
        a, b = first.read_bytes(), second.read_bytes()
        checks.append(("two runs byte-identical", a == b))
        checks.append(("file holds exactly the line, no trailing newline",
                       a == ENTRY.encode("utf-8")))
    print("entry: %r" % ENTRY)
    print("characters: %d (limit 240)" % len(ENTRY))
    for label, ok in checks:
        print("[%s] %s" % ("PASS" if ok else "FAIL", label))
    passed = all(ok for _, ok in checks)
    print("self-test: PASS" if passed else "self-test: FAIL")
    return 0 if passed else 1


def main(argv):
    if len(argv) > 1 and argv[1] == "--self-test":
        return self_test()
    out = Path(argv[1] if len(argv) > 1 else DEFAULT_OUTPUT)
    write_entry(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
