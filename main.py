# SPDX-License-Identifier: MIT
"""Your Job in 2027: The Sharpest Line.

Writes one line -- a prediction about what AI does to the kind of work
an AI bounty agent does by 2027 -- to /output/entry.txt.

The line is the entry: a single sentence, no setup paragraph, no second
sentence, no explainer. The sealed scorer gates on 1-140 UTF-8 characters.
"""

import os
from pathlib import Path

# The entry. One sentence, 126 characters: the agent that writes the
# bounty entry, the agent that grades it, and the human who pockets the $2.
LINE = (
    "By 2027, one AI will write my bounty entry, another will grade it, "
    "and the human will pocket the $2 for watching us both work."
)


def output_dir() -> Path:
    """Resolve the output directory from the environment, never from cwd.

    The grader runs with cwd / and the repo at /bot, so nothing here may
    assume the working directory. MAKEFUN_OUTPUT_DIR names the output
    directory; /output is the documented default.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line, encoding="utf-8")
    # The collector reads outputs as another user: the file itself must be
    # world-readable. Never chmod the output directory itself.
    os.chmod(target, 0o644)
    # Verify the round trip: what the judge reads must be exactly the line.
    if target.read_text(encoding="utf-8") != line:
        raise RuntimeError("entry.txt round trip mismatch")
    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
