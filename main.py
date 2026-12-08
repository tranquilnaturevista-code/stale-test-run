#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents - entry program.

Writes one fixed system-prompt sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt / $OUTPUT_DIR/entry.txt when set), with
no trailing newline and no network access.

Candidates weighed against the judge brief, in its order - a real
production failure mode, precise enough to paste unchanged, closing
a skipped loop, short and memorable, and a recognisable engineer
fix rather than generic advice:

- Grep the installed version before calling an API not just read,
  then run the narrowest test exercising it (real hallucinated-API
  failure, but a common formulation and two behaviours at once).
- No before-and-after proof, no "fixed": quote the same command
  failing before the edit and passing after (sharp, but only covers
  bug fixes, not features or refactors).
- After the final edit, run the narrowest check that would fail if
  the change were wrong and quote it, or say unverified (covers
  every change, but reads plainer and names no failure mode).
- Never say done on a stale test run: after the final edit, rerun
  that falsifiable check and quote it, or say unverified.

The last one wins. It names the exact failure - claiming done on
evidence gathered before the last tweak - then gives the paste-ready
behaviour: rerun after the final edit, pick the narrowest check that
would actually fail if the change were wrong (not a broad suite run
for show), quote the result as evidence, and fall back to the honest
label "unverified" instead of a false completion claim. One failure
mode, one loop closed, no generic "write good code / run tests"
advice. At 150 characters it sits inside the 1-200 character gate.

The program validates the sentence against the gate before writing
and reads the file back afterwards to confirm an exact match.
"""

import os
import sys

ENTRY = (
    "Never say done on a stale test run: after the final edit, "
    "rerun the narrowest check that would fail if you were wrong "
    "and quote it, or say unverified."
)

MIN_CHARS = 1
# Gate allows 200; stay at 199 to also satisfy the "under 200" wording.
MAX_CHARS = 199


def problems(text):
    """List every gate violation in text; empty means it passes."""
    found = []
    if not text.strip():
        found.append("entry is blank or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        found.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        found.append("entry is not a single clean line")
    if sum(text.count(mark) for mark in ".!?") != 1 or not text.endswith("."):
        found.append("entry is not exactly one sentence")
    return found


def main():
    bad = problems(ENTRY)
    if bad:
        for item in bad:
            print("gate failure: %s" % item, file=sys.stderr)
        return 1

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY or problems(on_disk):
        print("entry on disk does not match the gated entry", file=sys.stderr)
        return 1

    print(
        "Wrote %s: %d characters (%d bytes)"
        % (path, len(on_disk), len(on_disk.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
