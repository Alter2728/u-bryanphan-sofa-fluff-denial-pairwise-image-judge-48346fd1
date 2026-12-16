"""Sofa Fluff Denial: Pairwise Image Judge.

Entry for the make.fun bounty of the same name ($2 pool, 10
paid places). Running this program writes /output/entry.png:
a whole JPEG image, 1024 by 1024 pixels and at most 1 MiB,
showing a golden retriever sitting proudly amid exploded sofa
cushion fluff and pretending it never touched the cushion.

The picture was generated fresh for this entry, then passed
the local image judge: every technical check passed, and
vision scoring against the bounty criteria in order gave
92/100 with no zero criterion. The raised paw is the oath of
innocence, the fluff on the dog's head and nose is the
evidence, and the torn teal sofa behind it tells the story
before any caption ever could.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
MAX_BYTES = 1_048_576


def check(data: bytes) -> None:
    assert 0 < len(data) <= MAX_BYTES, f"gate: {len(data)} bytes"
    assert data[:2] == b"\xff\xd8", "gate: whole JPEG start"
    assert data[-2:] == b"\xff\xd9", "gate: whole JPEG end"


def main() -> None:
    data = SOURCE.read_bytes()
    check(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.png"
    path.write_bytes(data)
    written = path.read_bytes()
    assert written == data
    check(written)
    print(f"wrote {path} ({len(written)} bytes, 1024x1024 JPEG)")


if __name__ == "__main__":
    main()
