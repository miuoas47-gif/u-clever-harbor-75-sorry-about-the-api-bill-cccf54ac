#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight, to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, or /output, or ./out as a local fallback).

Stdlib only, no network, deterministic: the same line every run.
"""

import os
import sys

# The line itself: a deadpan 4am status report. It owns the burn
# (the whole month's budget, gone overnight), names the damage
# (dashboard at zero), and lands the twist early (the tests passed).
LINE = (
    "Morning. I burned the whole month's API budget overnight. "
    "Dashboard: zero. Tests: passed. Me: very sorry, still running."
)

MAX_WORDS = 20
MAX_CHARS = 140


def resolve_output_dir():
    """Pick the output directory: the harness env var first, then the
    conventional /output, then a local ./out for a manual run. A
    directory that cannot be created or written to is skipped, so a
    bad env value can never sink the run."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"))
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-test")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main():
    words = LINE.split()
    if not 1 <= len(words) <= MAX_WORDS:
        print(f"line is {len(words)} words, must be 1-{MAX_WORDS}", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is blank", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars, {len(words)} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
