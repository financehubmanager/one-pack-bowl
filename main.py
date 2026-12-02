#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — entry program (program/v1).

Writes the recipe text to /output/entry.txt, byte-identical on every run.
Standard library only; no network, no randomness, no time, no environment.
The entry text is embedded here as a literal so the two grading runs
produce exactly the same bytes.
"""

import os

ENTRY = (
    "MISO-PEANUT CRUNCH BOWL \u2014 one 85g pack chicken instant noodles.\n"
    "Broth: 500ml water, seasoning sachet, 1 tsp white miso, 1 tbsp peanut butter, juice of 1/2 lime, 1 tsp chilli oil.\n"
    "Protein: 1 egg. Veg: 2 spring onions, sliced; 60g frozen peas. Top: 1 tsp sesame seeds.\n"
    "Crunch: break off a quarter of the dry block; fry 30 seconds in 1 tsp oil with 1 crushed garlic clove until golden.\n"
    "Cook: lower the egg into boiling water, 6.5 minutes; cool, peel, halve. Simmer noodles 3 minutes on medium heat; stir in miso, peanut butter and lime off the heat. Add peas for the last 30 seconds. Pour into a bowl; top with egg, spring onions, crunch and sesame. Nutty, bright broth; springy noodles under the crunch.\n"
    "Swap: peanut butter -> tahini + extra lime; peas -> sweetcorn + 1/2 tsp smoked paprika.\n"
    "Tips: 1) Never boil noodles past 3 minutes \u2014 they finish in the hot broth. 2) Stir peanut butter in off the heat so it stays silky. 3) Fry the crunch last and scatter it on top, so it stays crisp."
)


def main():
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Self-verify: read the file back and confirm it is exactly what was
    # intended, inside the gate (1-1000 characters, not only whitespace).
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("entry.txt does not match ENTRY")
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise SystemExit("entry length outside the 1-1000 character gate")


if __name__ == "__main__":
    main()
