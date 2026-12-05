"""Rapid BTC Call Sprint.

Writes a single-sentence call on where the Bitcoin price goes next
to entry.txt (next to this file) and to /output/entry.txt, the path
the competition's sealed scorer reads in the grading sandbox.
The line is a fixed, deterministic string: no input, no network,
no randomness. A built-in gate check refuses to write an entry
that would fail the competition gate (UTF-8 text, 1-160 chars,
not only whitespace, a single sentence).

Call (revised for the final round, 2026-12-05 ~10:00 UTC, live BTC
~$44,500): reclaim $46,300 by Sunday. Round 1 ranked the earlier
$50,000-by-Monday call 2012 of 2090, so this version targets the
near $46,329 breakout level instead — forced selling flushed BTC
to $42,000, buyers held $45,000 twice, and the quantum fear is
fading as developers pledge fixes.
"""

import os

ENTRY = (
    "Bitcoin reclaims $46,300 by Sunday because the $42,000 plunge was "
    "forced selling, buyers held $45,000 twice, and quantum fear is "
    "fading as devs pledge fixes."
)

OUTPUT_PATHS = (
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    "/output/entry.txt",
)


def gate_check(text):
    """Mirror of the competition gate: 1-160 UTF-8 chars, not blank."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 160:
        raise ValueError(
            "entry is %d characters, gate requires 1-160" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    return True


def main():
    gate_check(ENTRY)
    for index, path in enumerate(OUTPUT_PATHS):
        directory = os.path.dirname(path)
        if directory:
            try:
                os.makedirs(directory, exist_ok=True)
            except OSError:
                # The copy next to this file is best-effort: in the
                # grading sandbox /bot is read-only, so creating or
                # writing entry.txt there raises PermissionError. Skip
                # it and keep going; the /output write below is the
                # one the scorer reads and stays strict.
                if index == 0:
                    continue
                raise
        try:
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(ENTRY)
            # Read back what was written: a silent or partial write must
            # fail loudly here instead of shipping a corrupted entry.
            with open(path, "r", encoding="utf-8", newline="") as handle:
                written = handle.read()
        except OSError:
            if index == 0:
                continue
            raise
        if written != ENTRY:
            raise ValueError(
                "read-back mismatch for %s: wrote %d chars, read %d"
                % (path, len(ENTRY), len(written))
            )
    print(ENTRY)


if __name__ == "__main__":
    main()
