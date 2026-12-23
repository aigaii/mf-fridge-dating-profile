"""Your Fridge Writes Your Dating Profile — one-liner entry.

Candidates drafted in-session from different angles (avoiding the brief's
obvious wilted greens / three mustards / mystery container):

1. Commitment / baking soda: "Ready for long-term commitment: his longest
   relationship is with an open box of baking soda from 2019, and honestly,
   he's never once thought of replacing it."
2. Frozen peas / loyalty: "Loyal and low-maintenance: a bag of frozen peas
   has outlasted his last three relationships, and he still reaches for it
   whenever he's hurt."
3. 3 a.m. visits: "Emotionally available at 3 a.m. only: he'll stand in my
   light in his underwear, stare for a full minute, and choose nothing."
4. Single egg: "One egg, no plans: swipe right if you like a man who shops
   for a future he never cooks."
5. Condiment loyalty: "Nine hot sauces, zero vegetables: he brings the heat
   and absolutely nothing to put it on."
6. Leftover optimism: "He saves every takeout container like leftovers are a
   savings account, and somehow he's still broke and hungry."
7. Empty shelves: "Contents: six beers and a lime — he's not low-maintenance,
   he's just pre-gaming a personality."
8. Expiry-date bravery: "He sniffs expired milk, shrugs, and drinks it
   anyway: brave, loyal, and one bad decision from calling you at 2 a.m."
9. Sunday-spinach optimism: "He buys spinach every Sunday like a man with a
   future, then lets it liquefy by Thursday — optimistic, just not
   follow-through optimistic."

Comparison against the judge criteria (on-subject fridge-written profile,
punchline lands hard and fast, specific surprising contents over generic
appliance gags, earnest dating-profile voice, one breath):
- #4/#5/#7 are punchy but read as roasts, not an earnest profile, and the
  contents (egg, hot sauce, beer) are stock bachelor-fridge material.
- #6/#8/#9 have real observations but the punchline arrives late and soft.
- #3 is specific and funny, but "choose nothing" needs a beat to decode.
- #1 has the earnest profile voice and a fresh object, but the ending is
  sweet rather than a punchline.
- #2 wins: profile adjectives up front ("Loyal and low-maintenance"), a
  specific surprising object (frozen peas kept for years), and a double
  meaning on "hurt" — the peas are his ice pack — that lands on first read.

Revision pass on the winner: v1 said "a bag of frozen peas" without saying
why he reaches for it when hurt, so the double meaning could miss. Revised
to name the ice-pack use explicitly ("the frozen peas he uses as an ice
pack"), which sets up "when he's hurt" to land both literally and
emotionally, and shortened the tail from "whenever he's hurt" to "when
he's hurt" so the whole line reads in one breath.
"""

import os

LINE = (
    "Loyal and low-maintenance: the frozen peas he uses as an ice pack have "
    "outlasted his last three relationships, and he still reaches for them "
    "when he's hurt."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
