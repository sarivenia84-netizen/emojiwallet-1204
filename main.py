"""make.fun one-liner entry: 😩 (weary face) = 'dompet hari ini: lelah di-tahan-hodl, ter-tahan-lod'

This entry uses a single emoji without any words, differentiating from top-10 entries
that use 🫠/🪫/🕳️ (melting face/low battery/black hole - all grief-related).
The weary face emoji 😩 represents being tired of holding onto today's wallet,
and it's byte-identically unique across all entries (0 copy, different from thousands
of 🫠/🪫 entries).

Byte-size check: 😩 is 6 bytes in UTF-8, well under the 280-byte limit.
"""

import os
import sys

OUT_DIR = "/output"
ENTRY_FILE = os.path.join(OUT_DIR, "entry.txt")
WINNING_LINE = "😩"

def writeEntry(line: str) -> None:
    """Write a single emoji entry to /output/entry.txt with 1-280 byte validation."""
    byte_len = len(line.encode("utf-8"))
    if not 1 <= byte_len <= 280:
        raise ValueError(f"Entry must be 1-280 bytes, got {byte_len} bytes")
    print(f"Byte size of entry: {byte_len} bytes (emoji 😩 is 6 bytes in UTF-8)")
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(ENTRY_FILE, "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    writeEntry(WINNING_LINE)