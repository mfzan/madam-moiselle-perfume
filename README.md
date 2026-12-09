# How to Make Madam Moiselle Perfume

A make.fun entry for the bounty
[u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374).

## What it does

`main.py` writes one short DIY perfume recipe — an original
"inspired by" recreation built from the public Madam Moiselle scent
notes — to `/output/entry.txt`. The recipe is a single line of at most
280 characters.

## The recipe

> Madam Moiselle: 10ml perfumer alcohol. Top: orange 2, mandarin 2, bergamot 1, orange blossom 1. Heart: Turkish rose 2, jasmine 2, ylang ylang 1, mimosa 1. Base: patchouli 2, white musk 2, vanilla 1, vetiver 1, tonka 1, opoponax 1. Macerate 4 wks. Patch-test; never use undiluted.

## Why these numbers

- **20 drops in 10 ml** of perfumer alcohol is about 1 ml of fragrance
  concentrate, roughly a 10% dilution — a standard eau de toilette
  strength, safe for skin once macerated.
- **Top (6 drops):** orange, mandarin, bergamot and orange blossom —
  the bright citrus opening of the published profile.
- **Heart (6 drops):** Turkish rose, jasmine, ylang ylang and mimosa —
  the floral core.
- **Base (8 drops):** patchouli, white musk, vanilla, vetiver, tonka
  and opoponax — the warm, musky dry-down.
- **Macerate 4 weeks** so the accords blend; **patch-test** before
  wearing, and never apply undiluted essential oils to skin.

This is an original recreation from the public notes only. The
commercial Madam Moiselle formula is proprietary and is not reproduced
here.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
