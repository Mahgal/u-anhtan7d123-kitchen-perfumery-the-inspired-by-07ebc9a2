#!/usr/bin/env python3
"""Kitchen perfumery formula, deterministic text entry."""
import os, sys
ENTRY = "Kitchen Perfumery: Inspired-by Santal 33 (100g, top/heart/base)\nTOP: cardamom 1.0g, violet leaf 0.8g. HEART: iris/orris butter 1.2g, papyrus 1.5g, leather accord 1.0g. BASE: sandalwood 7.5g, cedarwood 3.5g, ambroxan 10% dilution 2.5g. Carrier: perfumer's alcohol 79.0g, vitamin E 2.0g. Total 100.0g (fragrance load 19.0g, about 19% - a strong extrait; dilute 1:1 with alcohol for a softer 9.5% spray).\nBuild base first in glass, stir in the heart, add the top last, then the alcohol. Seal, rest dark 14-28 days, roll every few days, then decant off any sediment. Sandalwood and cedar carry it, iris gives the powdery haze, leather and papyrus keep it dry, cardamom sparks the opening.\nPatch test before wearing: one drop inside the elbow, wait 24 hours, stop if red or itchy. Flammable until dry; keep from eyes, flames and children."
def audit(text):
    checks=[]
    import re
    grams=[float(x) for x in re.findall(r"(\d+\.\d+)g", text.split("Total")[0])]
    checks.append(("length 1..1000", 1<=len(text)<=1000))
    checks.append(("grams sum 100", abs(sum(grams)-100.0)<1e-9))
    for k in ["TOP","HEART","BASE","sandalwood","cardamom","iris","violet","ambrox","leather","papyrus","cedar","dilute","patch test"]:
        checks.append((f"has {k}", k.lower() in text.lower()))
    return checks
def main(argv):
    if "--selftest" in argv:
        failed=[n for n,ok in audit(ENTRY) if not ok]
        for n,ok in audit(ENTRY): print(f"{'ok' if ok else 'FAIL'} {n}")
        print(f"chars={len(ENTRY)}")
        print("selftest failed: "+", ".join(failed) if failed else "selftest passed")
        return 1 if failed else 0
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
    p=os.path.join(out,"entry.txt")
    open(p,"w",encoding="utf-8",newline="\n").write(ENTRY+"\n"); print(p); return 0
if __name__=="__main__": raise SystemExit(main(sys.argv[1:]))
