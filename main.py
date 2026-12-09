"""A cat's one-line review of its human's life choices.

Entry for the make.fun bounty "Your Cat's One-Line Review of Your Life
Choices" (u-azazex-your-cat-s-one-line-review-of-your-life-101bca70).

The program writes one text to /output/entry.txt: a single line of
plain UTF-8, no trailing newline. It is fully deterministic: every
run writes the same bytes.
"""

import os

REVIEW = (
    "She moved cities for a raise, unpacked my blanket before her bed, "
    "and cries in a kitchen with no sun patch."
)


def main() -> None:
    # Gate check: the entry must be one line, 1-199 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError(f"review is {len(REVIEW)} chars, gate is 1-199")
    if "\n" in REVIEW or not REVIEW.strip():
        raise ValueError("review must be a single non-empty line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != REVIEW:
            raise ValueError("written entry does not match the review")


if __name__ == "__main__":
    main()
