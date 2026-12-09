"""Describe Your Cat in One Line — deterministic entry writer."""

import os

ENTRY = (
    "Three legs, zero humility: he outruns the dog, steals the warm chair, "
    "and still cries at a closed door he can push open."
)
MAX_CHARS = 200


def main() -> None:
    # Gate: one line only, within the competition's character limit.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= MAX_CHARS
    default_dir = "/output" if os.path.isdir("/output") else "output"
    out_dir = os.environ.get("OUTPUT_DIR", default_dir)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
