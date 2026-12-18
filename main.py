"""One cold brew concentrate formula, in at most 180 characters.

Every character is spent on something a beginner can weigh, time or
do: a 1:6 coffee-to-water ratio (100g to 600g) that dilutes 1:1 to
a balanced 1:12 cup, a sea-salt grind cue anyone can picture, a
16-hour fridge steep that fits overnight, double filtering for a
clean cup, and one anti-bitterness secret -- never squeeze the
grounds, because the last pressed drops carry the harsh, ashy
compounds the long cold steep was chosen to avoid.
"""

from pathlib import Path

# Ratio first, in grams, with the grind described by a kitchen
# object rather than a dial number no two grinders share.
RATIO = "100g coarse coffee (sea-salt grind) + 600g cold water"

# One vessel, one stir, one overnight steep: nothing to babysit.
STEEP = "stir in jar, steep 16h fridge"

# Double filtering removes the fines that keep extracting in the
# glass; equal-parts dilution lands the concentrate at drinking
# strength without arithmetic.
FINISH = "Filter twice, dilute 1:1"

# The secret is a prohibition, not an ingredient: squeezing the
# bed forces bitter fines through the filter at the very end.
SECRET = "Secret: never squeeze the grounds—bitterness stays behind"


def assemble_entry():
    """Join ratio, steep, finish and secret in brewing order."""
    steps = [RATIO, STEEP]
    for step in steps + [FINISH, SECRET]:
        if not step or step != step.strip():
            raise ValueError(f"step is empty or padded: {step!r}")
    return "; ".join(steps) + ". " + FINISH + ". " + SECRET + "."


def check_entry(text):
    """Refuse a recipe missing any required, checkable element."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-180")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    # Grams of coffee and water, grind cue, steep time, dilution
    # ratio and the anti-bitterness secret must all be present.
    for required in ("100g", "600g", "sea-salt", "16h", "1:1",
                     "never squeeze"):
        if required not in text:
            raise ValueError(f"recipe is missing {required!r}")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
