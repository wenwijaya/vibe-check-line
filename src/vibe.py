"""vibe.py -- a tiny single-file Python program with exactly one job.

The whole codebase is this one file, and its whole job is to write a single
line about itself into entry.txt. Nothing else lives here: no config, no
helpers, no tests, no second opinion. It knows one sentence and it says it
with total confidence.
"""

import os
import stat
import sys

LINE = (
    # The line names the vibe of this very file: one file, one job, one
    # sentence, written about itself by itself.
    "My codebase is a single Python file whose only job is writing this "
    "sentence about itself, and it does it with the confidence of a program "
    "that has never once been asked to do anything else."
)


def main() -> int:
    """Write the one line to entry.txt and exit 0, whatever happens."""
    try:
        os.umask(0o022)
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(out_dir, exist_ok=True)
        os.chmod(out_dir, 0o755)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
        os.chmod(path, 0o644)
    except Exception as exc:  # noqa: BLE001 -- still write what we can
        try:
            sys.stderr.write("vibe: %s\n" % exc)
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
