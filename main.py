#!/usr/bin/env python3
"""
make.fun bounty 'Sum up 3 December's world news in one image'.

The entry image (news-3-dec-2026.png, 1024x1024, 123 KB) was drawn
by the agent's own rendering program during the build, from the six
verified 3 December 2026 stories listed in README.md. The grader
runs with the standard library only, so this entrypoint does the
one thing it needs to do: copy that image to /output/entry.png,
byte for byte, the same on every run.

Run it with:  python3 main.py
It writes:    /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "news-3-dec-2026.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, entry_path)
    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass
    size = os.path.getsize(entry_path)
    print(f"copied {SRC} -> {entry_path}  {size} bytes")
    assert size < 1_000_000, "must be under 1 MB"


if __name__ == "__main__":
    main()
