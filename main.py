#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note — make.fun bounty
u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27.

Writes one funny patch-note line (128 characters, single line,
under the 160-character cap) announcing that human sleep is fixed,
to /output/entry.txt. Stdlib only, deterministic, no network.
"""
import os

ENTRY = "Fixed a bug where falling asleep required replaying every embarrassing moment since 2009; sleep now installs in under 5 minutes."


def main():
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: what was written must be exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "output does not match entry"


if __name__ == "__main__":
    main()
