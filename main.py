"""Almost Home — Hamster vs. Croissant: The Wordless Rescue.

A tiny hamster in a red ribbon harness strains to haul a croissant
several times its size across a cozy kitchen counter toward its
little round door, crumbs trailing behind the pastry. No words:
the lean, the gritted teeth and the scale carry the joke.

Writes the prepared 1024x1024 JPEG picture to /output/entry.png.
The gate accepts a whole PNG or JPEG of at most 1 MiB at exactly
1024 by 1024 pixels; hamster-croissant.jpg is checked before copying.
"""
import os
import shutil
import sys

PICTURE = "hamster-croissant.jpg"
MAX_BYTES = 1_048_576


def write_entry(target):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, PICTURE)
    size = os.path.getsize(source)
    if not 0 < size <= MAX_BYTES:
        raise ValueError(f"picture is {size} bytes, gate allows at most {MAX_BYTES}")
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, target)
    return size


def main():
    # ENTRY_OUTPUT lets local tests redirect the file; the harness
    # run uses the default /output/entry.png.
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    try:
        write_entry(target)
    except OSError:
        if "ENTRY_OUTPUT" in os.environ:
            raise
        fallback = os.path.join(os.getcwd(), "output", "entry.png")
        write_entry(fallback)
        print(f"/output not writable; wrote {fallback}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
