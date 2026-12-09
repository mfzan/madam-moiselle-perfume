#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume - make.fun entry.

Writes one short DIY recipe (an original 'inspired by' recreation built
from the public scent notes) to /output/entry.txt.

Recipe design: 20 drops of essential oil / aroma chemical in 10 ml of
perfumer alcohol is about 1 ml of fragrance concentrate, i.e. roughly a
10% dilution - a standard eau de toilette strength. The drops are split
across the three accords so the scent opens citrusy, turns floral, and
dries down warm and musky, matching the published Madam Moiselle notes.
"""

import os
import stat

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280

# (note name, drops) per accord, in the order the scent unfolds.
TOP = [
    ("orange", 2),
    ("mandarin", 2),
    ("bergamot", 1),
    ("orange blossom", 1),
]

HEART = [
    ("Turkish rose", 2),
    ("jasmine", 2),
    ("ylang ylang", 1),
    ("mimosa", 1),
]

BASE = [
    ("patchouli", 2),
    ("white musk", 2),
    ("vanilla", 1),
    ("vetiver", 1),
    ("tonka", 1),
    ("opoponax", 1),
]


def _accord(label, notes):
    parts = ", ".join("{} {}".format(name, drops) for name, drops in notes)
    return "{}: {}.".format(label, parts)


def build_recipe():
    total_drops = sum(d for _, d in TOP + HEART + BASE)
    assert total_drops == 20, "drop counts must total 20 for a ~10% dilution"
    recipe = (
        "Madam Moiselle: 10ml perfumer alcohol. "
        + _accord("Top", TOP)
        + " "
        + _accord("Heart", HEART)
        + " "
        + _accord("Base", BASE)
        + " Macerate 4 wks. Patch-test; never use undiluted."
    )
    # Every published note must appear verbatim in the recipe.
    for name, _ in TOP + HEART + BASE:
        assert name in recipe, "missing note: {}".format(name)
    return recipe


def main():
    os.umask(0o022)
    recipe = build_recipe()
    if not (1 <= len(recipe) <= MAX_CHARS):
        raise SystemExit(
            "recipe is {} chars, must be 1-{} chars".format(len(recipe), MAX_CHARS)
        )
    # Create /output if it is missing, but never chmod the directory
    # itself: it may be root-owned in the grading sandbox.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(recipe)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
