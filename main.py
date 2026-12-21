"""Entry for the make.fun bounty: What the Fridge Grumbles at 2 AM.

Writes the fridge's one-line 2 AM complaint to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to the current directory).
"""

import os

# The baking soda was supposed to absorb odors. It quit, so the fridge
# absorbs everything else instead: secrets, and the onion.
ENTRY_TEXT = (
    "The baking soda quit in June. "
    "Since then I've been absorbing your secrets and the onion."
)
OUTPUT_FILENAME = "entry.txt"


def write_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    return output_path


def main():
    write_entry()


if __name__ == "__main__":
    main()
