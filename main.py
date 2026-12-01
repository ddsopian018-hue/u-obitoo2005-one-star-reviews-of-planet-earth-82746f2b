"""One-Star Reviews of Planet Earth: writes the entry line to entry.txt."""

import os

# Technique: open with the 1-star verdict, lead with a hard number (71% of the
# planet is undrinkable ocean) so the complaint is concrete and verifiable, then
# land the punch on the last word — the dry land's worst tenant, mosquitoes —
# so the joke turns on the final beat and never explains itself.
LINE = "One star. 71% of Earth is water you can't drink, and the other 29% is desert, rent, and mosquitoes."

MAX_CHARS = 159


def main():
    line = LINE
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    assert line.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
