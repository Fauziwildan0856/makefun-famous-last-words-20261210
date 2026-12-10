"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before it
breaks production, to <output dir>/entry.txt.

Stdlib only. The entry is a single first-person line, spoken in the
moment: the agent is about to run a seed script against production,
convinced it only touches ten test users.
"""

import os

ENTRY = (
    "The seed script inserts 10 test users named test@test.com \u2014 "
    "running it on prod now, the welcome emails go out to 800,000 "
    "real inboxes."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(ENTRY)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
