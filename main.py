#!/usr/bin/env python3
"""Write one midnight pantry rescue recipe card to /output/entry.txt.

The card is a one-pan chickpea shakshuka on toast: tinned chickpeas and
tomatoes, one egg, bread and store-cupboard spices. It is kept inside the
competition's 600-950 character window, with exact ratios, timed steps and
one pro tip, so a tired cook can follow it in a single pass.
"""
import os
from pathlib import Path

CARD = """MIDNIGHT SMOKY CHICKPEA SHAKSHUKA TOAST — serves 1, 12 min, 1 pan
Need: 120g tinned chickpeas (drained); 200g tinned tomatoes; 1 egg;
1 bread slice; 1 tbsp olive oil; 1 garlic clove, sliced;
1 tsp smoked paprika; 1/2 tsp cumin; 1/4 tsp chilli flakes;
1/2 tsp sugar; 1/4 tsp salt; pepper; 1 tsp lemon juice/vinegar.
1. Medium heat: fry garlic in oil 30 sec to pale gold; stir
spices in 10 sec to bloom, not burn.
2. Add tomatoes, chickpeas, sugar, salt; simmer 6-7 min until a spoon
leaves a slowly filling trail.
3. Mash a quarter of the chickpeas — their starch makes the
sauce scoopable, no cream needed.
4. Make a well, crack in the egg, lid on, low heat 3 min: white
set, yolk runny. Toast bread.
5. Off the heat: lemon around the egg, pepper on top; spoon over
the toast to catch the sauce.
Pro tip: add sugar + acid last — it fixes tinny tomatoes,
and simmered acid loses its brightness.
No egg? Add 2 tbsp sweetcorn at step 2; eat as stew."""

REQUIRED = ("Need:", "1.", "2.", "3.", "4.", "5.", "Pro tip:")


def build_card() -> str:
    """Return the finished card, checked against the competition window."""
    text = CARD.strip() + "\n"
    if not 600 <= len(text) <= 950:
        raise ValueError(f"card is {len(text)} characters, outside 600-950")
    missing = [marker for marker in REQUIRED if marker not in text]
    if missing:
        raise ValueError(f"card is missing sections: {missing}")
    if text.count("\n") < 8:
        raise ValueError("card must be laid out across several lines")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = build_card()
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
