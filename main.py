#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — variant A (Wi-Fi dies mid-call).

Writes the final entry text to /output/entry.txt first, then best-effort
copies it to the repo root as entry.txt (guarded so a read-only grader
sandbox never crashes the run). No network, no secrets, no file reads
outside the repo. Deterministic: same bytes every run.
"""

import os
import shutil

ENTRY = "ERR_INTERNET_DISCONNECTED: Your Wi-Fi died mid-sentence, so your boss now thinks you resigned mid-word."


def main() -> None:
    # Gate self-check: the entry must be 1-180 chars of non-whitespace text.
    assert 1 <= len(ENTRY.strip()) <= 180, "entry fails the 1-180 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    try:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(repo_root, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
