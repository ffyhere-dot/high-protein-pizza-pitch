"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt (or ./output/entry.txt when run locally without a
sandbox /output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (one kilo of pizza, protein made
# concrete with ingredients and amounts, eating sold, home-oven
# practical); the winner was picked over the rest:
# 1. "This pizza weighs a kilo and carries about 130 g of protein
#    — and yes, you eat the whole thing. Mix 250 g Greek yogurt
#    with 250 g self-raising flour for a no-yeast crust, load it
#    with 150 g tomato passata, 150 g mozzarella and 150 g chicken
#    breast, scatter peppers and onion, bake 18 minutes at 220 °C.
#    Crispy edges, stretchy cheese, chicken in every bite. One
#    pizza, one sitting, zero guilt — and enough protein to count
#    as dinner and a post-workout meal."
# 2. "One kilo, 130 grams of protein, and it still tastes like
#    pizza night. The base is 250 g Greek yogurt kneaded with
#    250 g self-raising flour — no yeast, no waiting. Spread 150 g
#    tomato passata, then 150 g low-fat mozzarella and 150 g
#    shredded chicken breast, plus peppers and red onion to top up
#    the kilo. 220 °C, 18 minutes, and the crust comes out golden,
#    chewy and properly loaded. A whole pizza you can finish
#    without the food coma — bake it tonight."
# 3. "Forget the sad diet slice — this is a whole kilo of pizza
#    with around 130 g of protein in it. The trick is the crust:
#    250 g Greek yogurt worked into 250 g self-raising flour,
#    rolled out and topped with 150 g passata, 150 g mozzarella
#    and 150 g chicken breast, finished with peppers and onion.
#    Eighteen minutes at 220 °C and you get a golden, chewy base,
#    bubbling cheese and real toppings — a full pizza that eats
#    like a cheat meal and fuels like a gym meal."
# 4. "One kilo of pizza, about 130 g of protein, no compromise.
#    The base is 250 g Greek yogurt + 250 g self-raising flour —
#    knead, roll, done, no yeast. Top with 150 g passata, 150 g
#    mozzarella, 150 g chicken breast and a handful of peppers and
#    onion. 18 minutes at 220 °C gives you a golden crust,
#    bubbling cheese and a pizza you can actually finish. It
#    tastes like Friday night and works like a meal plan."
# 5. "I stopped ordering takeaway the night I baked this: a full
#    kilo of pizza with roughly 130 g of protein. The crust is
#    just 250 g Greek yogurt and 250 g self-raising flour, kneaded
#    in five minutes — no yeast, no proving. Then 150 g passata,
#    150 g mozzarella, 150 g chicken breast, peppers and onion,
#    18 minutes at 220 °C. The base goes golden and chewy, the
#    cheese bubbles, and you eat the whole kilo feeling full, not
#    stuffed."
# 6. "Want a kilo of pizza that actually feeds your training?
#    Start with the crust: 250 g Greek yogurt + 250 g
#    self-raising flour, kneaded and rolled in five minutes, no
#    yeast needed. Spread 150 g tomato passata, add 150 g low-fat
#    mozzarella and 150 g sliced chicken breast, then peppers and
#    red onion. Bake 18 minutes at 220 °C until the edges crisp
#    and the cheese bubbles. About 130 g of protein in the whole
#    pizza — real food, shop-bought ingredients, one tray,
#    tonight."
# 7. "A whole kilo of pizza, 130 g of protein, and not a single
#    sad ingredient. The base — 250 g Greek yogurt folded into
#    250 g self-raising flour — bakes golden and chewy in 18
#    minutes at 220 °C. On top: 150 g rich tomato passata, 150 g
#    mozzarella that actually stretches, 150 g chicken breast,
#    peppers and red onion. Every slice is a proper pizza slice
#    that just happens to carry a day's worth of protein. Make it
#    tonight, thank yourself tomorrow."
# Winner: #1. It opens with the hook that answers the brief's
# boldest claim (a whole kilo, and yes, you eat it all), gives the
# full protein breakdown in grams so the ~130 g total is checkable
# (250 + 250 + 150 + 150 + 150 g, peppers and onion topping up the
# kilo), sells the eating with concrete texture (crispy edges,
# stretchy cheese, chicken in every bite) rather than adjectives,
# stays practical (no yeast, one temperature, one time), and closes
# on a tight two-beat payoff.
LINE = (
    "This pizza weighs a kilo and carries about 130 g of protein "
    "\u2014 and yes, you eat the whole thing. Mix 250 g Greek "
    "yogurt with 250 g self-raising flour for a no-yeast crust, "
    "load it with 150 g tomato passata, 150 g mozzarella and "
    "150 g chicken breast, scatter peppers and onion, bake 18 "
    "minutes at 220 \u00b0C. Crispy edges, stretchy cheese, "
    "chicken in every bite. One pizza, one sitting, zero guilt "
    "\u2014 and enough protein to count as dinner and a "
    "post-workout meal."
)

MAX_CHARS = 600

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed pitch, 1-600 characters, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry.txt is only whitespace", file=sys.stderr)
        return 1
    if written != written.strip():
        print("error: entry.txt has leading or trailing whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
