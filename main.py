#!/usr/bin/env python3
"""news-25-b34-heroalt entry runner (stdlib only).

The graded image is rendered at build time by gen.py (Pillow) and
committed to this repo as entry.png. At grade time this script only
copies that pre-rendered file into the grader output directory.

Stdlib only: os / shutil / sys. No third-party imports, because the
grader runs in a standard-library-only environment.

Layout (1024x640):
  - Header with DATE CHECK: Wednesday 25 November 2026
  - One big Shenzhou / Tiangong hero scene (left)
  - Two hero cards: Trump tariffs, AI chip selloff (right)
  - Grid of 47 numbered story cards below (10 regions)
  - 50 stories total, all dated 25 November 2026.
"""

import os
import shutil
import sys

# Name of the pre-rendered image committed next to this script.
ENTRY_FILENAME = "entry.png"

# Fallback output directory when the grader does not set one.
DEFAULT_OUTPUT_DIR = "out"


def output_path():
    """Resolve the grader output path for entry.png."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def source_path():
    """Locate entry.png next to this script, wherever it is run from."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_FILENAME)


def main(argv):
    """Copy the pre-rendered entry.png into the output directory."""
    src = source_path()
    dst = output_path()

    if not os.path.isfile(src):
        sys.stderr.write("entry.png missing next to main.py: %s\n" % src)
        return 1

    out_dir = os.path.dirname(dst)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    # Binary copy: the graded bytes must be byte-identical to entry.png.
    shutil.copyfile(src, dst)

    size = os.path.getsize(dst)
    if size <= 0:
        sys.stderr.write("copied entry.png is empty\n")
        return 1

    sys.stdout.write("copied %s -> %s (%d bytes)\n" % (src, dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
