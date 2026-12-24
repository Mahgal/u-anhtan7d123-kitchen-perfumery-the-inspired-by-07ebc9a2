#!/usr/bin/env python3
"""Kitchen perfumery: an inspired-by Santal 33, built in layers.

The same woody, powdery idea as its oil-based cousin, but structured
the way perfumers actually talk -- top, heart, base -- and carried
in perfumer's alcohol so it sprays. Layers are data; the printed
formula and the audited formula are one and the same.
"""

import os
import re
import sys

# Layer by layer, grams per 100 g batch.
LAYERS = [
    ("TOP", [("cardamom", 1.0), ("violet leaf", 0.8)]),
    ("HEART", [("iris/orris butter", 1.2), ("papyrus", 1.5),
               ("leather accord", 1.0)]),
    ("BASE", [("sandalwood", 7.5), ("cedarwood", 3.5),
              ("ambroxan 10% dilution", 2.5)]),
]
CARRIER = [("perfumer's alcohol", 79.0), ("vitamin E", 2.0)]

METHOD = (
    "Build the base first in glass, stir in the heart, add the top "
    "last, then pour in the alcohol. Seal the bottle and rest it "
    "somewhere dark for 14-28 days, rolling it every few days, then "
    "decant it off any sediment. Sandalwood and cedar carry the "
    "whole thing, iris lays a powdery haze over the woods, leather "
    "and papyrus keep it dry rather than sweet, and the cardamom "
    "sparks in the first minute before settling down."
)

SAFETY = (
    "Patch test before wearing: one drop inside the elbow, wait "
    "24 hours, and stop if the skin turns red or itchy. Flammable "
    "until dry; keep away from eyes, flames and children."
)


def all_ingredients():
    for _, items in LAYERS:
        yield from items
    yield from CARRIER


def build_entry():
    """Render top/heart/base text; totals computed, never typed."""
    parts = ["Kitchen Perfumery: Inspired-by Santal 33 "
             "(100g, top/heart/base)"]
    for layer, items in LAYERS:
        rendered = ", ".join(f"{name} {grams:.1f}g"
                             for name, grams in items)
        parts.append(f"{layer}: {rendered}.")
    carrier = ", ".join(f"{name} {grams:.1f}g"
                        for name, grams in CARRIER)
    fragrance = sum(g for _, items in LAYERS for _, g in items)
    total = sum(g for _, g in all_ingredients())
    parts.append(
        f"Carrier: {carrier}. Total {total:.1f}g "
        f"(fragrance load {fragrance:.1f}g, about {fragrance:.0f}% -- "
        f"a strong extrait; dilute 1:1 with alcohol for a softer "
        f"{fragrance / 2:.1f}% spray)."
    )
    parts.append(METHOD)
    parts.append(SAFETY)
    return "\n".join(parts)


ENTRY = build_entry()


def audit(text):
    """Verify length, the 100 g sum, every layer and the warnings."""
    checks = []
    head = text.split("Total")[0]
    grams = [float(x) for x in re.findall(r"(\d+\.\d+)g", head)]
    checks.append(("length 1..1000", 1 <= len(text) <= 1000))
    checks.append(("grams sum 100", abs(sum(grams) - 100.0) < 1e-9))
    checks.append(("ten ingredients", len(grams) == 10))
    lowered = text.lower()
    for key in ("top", "heart", "base", "sandalwood", "cardamom",
                "iris", "violet", "ambrox", "leather", "papyrus",
                "cedar", "dilute", "patch test"):
        checks.append((f"has {key}", key in lowered))
    checks.append(("maceration stated", "14-28 days" in text))
    fragrance = sum(g for _, items in LAYERS for _, g in items)
    checks.append(("fragrance load 19g", abs(fragrance - 19.0) < 1e-9))
    return checks


def main(argv):
    if "--selftest" in argv:
        results = audit(ENTRY)
        for name, ok in results:
            print(f"{'ok' if ok else 'FAIL'} {name}")
        print(f"chars={len(ENTRY)}")
        failed = [name for name, ok in results if not ok]
        print("selftest failed: " + ", ".join(failed)
              if failed else "selftest passed")
        return 1 if failed else 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
