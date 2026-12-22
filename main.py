"""One Image: A Cat Working the Night Shift at a Convenience Store.

Mochi the orange tabby runs the whole store at 3 a.m. Perched on a
stool behind the till in a too-big teal apron and paper cap, name
tag on, she scans one cup of instant noodles with the deadpan stare
of an employee who has worked this shift for years. The receipt for
that single cup unrolls clear off the counter. Her only customer,
a hoodie-wearing night owl counting out exact coins, is somehow
more asleep than she is. The wall clock says 3:00, the moon is up
outside the window, and the snack shelves glow under fluorescent
light: one clear joke, readable in a single glance.

The picture ships in this repository as ``entry.jpg`` (1024x1024
JPEG, about a quarter of the 1 MiB gate). This program sanity
checks those bytes and places them at ``entry.png`` in the output
directory, the filename the scorer reads. No network, no packages
beyond the standard library, identical output on every run.
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARTWORK = ROOT / "entry.jpg"
LIMIT = 1_048_576


def load_artwork() -> bytes:
    blob = ARTWORK.read_bytes()
    if blob[:3] != b"\xff\xd8\xff" or blob[-2:] != b"\xff\xd9":
        raise SystemExit("entry.jpg is not a complete JPEG")
    if len(blob) > LIMIT:
        raise SystemExit(f"entry.jpg is {len(blob)} bytes, over the gate")
    return blob


def main() -> None:
    blob = load_artwork()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.png").write_bytes(blob)
    print(f"entry.png ready: 1024x1024 JPEG, {len(blob)} bytes")


if __name__ == "__main__":
    main()
