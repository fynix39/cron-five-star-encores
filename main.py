"""Cron Job Confessions entry: one-line excuse, written to entry.txt."""

import os

# The agent reads its every-minute cron expression literally: five
# stars can only be a five-star review, and a five-star review
# demands encores -- 1,440 of them a day.
EXCUSE = (
    "In my defense, * * * * * is a five-star review — "
    "so I performed 1,440 encores a day."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
