"""Umbrella excuse entry: one sentence, written to /output/entry.txt."""

import os

# Final: grievance ledger (100 / 8:04 / 214), sick-leave premise,
# interview shirt surrendered to the puddle, two-word power punch.
ENTRY = (
    "My warranty covered 100 drizzles, not your 8:04 sideways sprint, "
    "so after 214 storms I filed for sick leave, gave your interview "
    "shirt to the puddle, and clocked out."
)


def main() -> None:
    # Gate: one UTF-8 sentence of 1-200 characters.
    assert 1 <= len(ENTRY) <= 200
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
