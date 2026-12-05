"""Deliver the finished front page for news-image-20261204.

The artwork itself (entry.png, 1024x1024) ships in this repository next
to this file. This entrypoint only moves those bytes into the grader's
output directory, so the run is fully deterministic: no drawing, no
network, no clock, no randomness. Standard library only.
"""

import hashlib
import pathlib
import sys

SOURCE_NAME = "entry.png"
TARGET_DIR = pathlib.Path("/output")
TARGET_NAME = "entry.png"
# The front page is a 1024x1024 PNG with 36 dated, sourced stories:
# 3 pictured leads (Kyiv, F-16 over Hormuz, AI-stock rout), 10 pictured
# mid cards, a world map and a 23-item ALSO panel, plus a date-check strip.
EXPECTED_MIN_BYTES = 100_000


def fetch_source_bytes() -> bytes:
    here = pathlib.Path(__file__).resolve().parent
    candidate = here / SOURCE_NAME
    if not candidate.is_file():
        raise SystemExit(f"missing deliverable next to main.py: {candidate}")
    payload = candidate.read_bytes()
    if len(payload) < EXPECTED_MIN_BYTES:
        raise SystemExit(f"deliverable looks truncated: {len(payload)} bytes")
    return payload


def place_entry(payload: bytes) -> pathlib.Path:
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    destination = TARGET_DIR / TARGET_NAME
    destination.write_bytes(payload)
    return destination


def main() -> int:
    payload = fetch_source_bytes()
    placed = place_entry(payload)
    digest = hashlib.sha256(payload).hexdigest()
    print(f"placed {placed} ({len(payload)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
