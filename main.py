"""The Honest Excuse: one line for the boss, written to /output/entry.txt."""

import os

EXCUSE = (
    "I sat down to finish it four times this week; each time Slack produced "
    "one 'quick question,' and 47 quick questions later it was Friday and "
    "the report was still just a very confident title page."
)


def main() -> None:
    # The gate accepts 1 to 280 characters; fail loudly rather than
    # ever writing a line the judge would never see.
    if not 1 <= len(EXCUSE) <= 280:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, gate is 1-280")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry:
        entry.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
