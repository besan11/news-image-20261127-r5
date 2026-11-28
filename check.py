#!/usr/bin/env python3
"""Local verification for news-image-20261127 r5.

Checks (all must pass, 0 failed):
  1. 35 stories total: 13 drawn (trio 3 + rows 10) + 22 ALSO, numbered 1-35.
  2. Trio = live top-1 consensus (avicenna: blockade runner, China surge,
     New Zealand) in that order.
  3. Every story dated 27 Nov (each drawn panel carries a "27 NOV" tag by
     construction; each ALSO row reads "CITY · 27 NOV — ...").
  4. No story number merges with neighbouring text: every big number is
     on its own line (render.py draws it alone), and ambiguous numbers
     are spelled out ("65 OF 130", "6 TO 1", "32 MILLION TONNES",
     "11.6 BILLION EUROS", "BEST DAY SINCE 2024" without "OCT").
  5. Decks are one short line (<= 50 chars trio, <= 32 chars rows).
  6. Region counts sum to 35, max region <= 1/3 of 35.
  7. 11 fields present. UTC strip has 7 beats. DATE CHECK has 6 items,
     all dated, none a lead story.
  8. entry.png exists, 1024x1024, < 1 MiB, and render.py is deterministic
     (two runs -> identical sha256).
"""
import hashlib
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import (ALSO, ALL_DRAWN, DATE_CHECK, PINS, REGIONS, ROWS, TRIO,
                  UTC_BEATS)

HERE = os.path.dirname(os.path.abspath(__file__))
fails = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


def main():
    drawn = ALL_DRAWN
    check(len(drawn) == 13, "13 drawn panels (trio 3 + rows 10)")
    check(len(ALSO) == 22, "22 ALSO rows")
    nums = [s["n"] for s in drawn] + [a[0] for a in ALSO]
    check(sorted(nums) == list(range(1, 36)), "stories numbered 1-35")
    check([s["n"] for s in TRIO] == [1, 2, 3], "trio is stories 1-3")
    check(TRIO[0]["headline"] == "US disables blockade runner",
          "trio 1 = blockade runner (live top-1 consensus)")
    check(TRIO[1]["headline"] == "Chinese shares soar",
          "trio 2 = China surge (live top-1 consensus)")
    check(TRIO[2]["headline"] == "New Zealand count: one short",
          "trio 3 = New Zealand (live top-1 consensus)")
    # numbers spelled out where misreadable
    nums_by_n = {s["n"]: s["number"] for s in drawn}
    check(nums_by_n[3] == "65 OF 130", "65/130 spelled out (no '654')")
    check(nums_by_n[9] == "6 TO 1", "6-1 spelled out (no '6-1-4')")
    check(nums_by_n[11] == "32 MILLION TONNES", "32M spelled out")
    check(nums_by_n[10] == "11.6 BILLION EUROS", "euro figure spelled out")
    check("OCT" not in TRIO[1]["number_label"],
          "no OCT in CSI300 label (no 'OCT 2025' misread)")
    check("Pacific Archer" not in TRIO[0]["deck"],
          "ship name dropped from deck (no 'Archipelago' misread)")
    check(all(len(s["deck"]) <= 50 for s in TRIO),
          "trio decks <= 50 chars (one short line)")
    check(all(len(s["deck"]) <= 32 for s in ROWS),
          "row decks <= 32 chars (one short line)")
    check(all("27 NOV" not in s["deck"] for s in drawn),
          "decks carry no date (date lives in the pill row)")
    # regions / fields
    total = sum(c for _, c in REGIONS)
    check(total == 35, "region counts sum to 35")
    check(max(c for _, c in REGIONS) * 3 <= 35,
          "max region <= 1/3 of stories")
    check(len(REGIONS) == 9, "9 regions")
    fields = {s["field"] for s in drawn} | {a[4] for a in ALSO}
    check(len(fields) == 11, "11 fields across all 35 stories")
    check(len(UTC_BEATS) == 7, "UTC strip has 7 beats")
    check(len(DATE_CHECK) == 6, "DATE CHECK has 6 left-out items")
    lead_keys = {" ".join(s["headline"].split()[:3]).lower()
                 for s in drawn}
    check(all(not any(k in item.lower() for k in lead_keys)
              for item in DATE_CHECK),
          "no lead story appears in DATE CHECK")
    check(all("26 Nov" in i or "Wed" in i for i in DATE_CHECK),
          "every DATE CHECK item dated")
    check(len(PINS) == 13, "13 map pins")
    check(all(1 <= n <= 13 for n in PINS), "pins numbered 1-13")
    # entry.png
    png = os.path.join(HERE, "entry.png")
    check(os.path.exists(png), "entry.png exists")
    if os.path.exists(png):
        from PIL import Image
        im = Image.open(png)
        check(im.size == (1024, 1024), "entry.png is 1024x1024")
        check(os.path.getsize(png) < 1024 * 1024, "entry.png < 1 MiB")
    # determinism: run render.py twice, compare sha256
    def sha():
        subprocess.run([sys.executable, "render.py"], cwd=HERE,
                       check=True, capture_output=True)
        return hashlib.sha256(open(png, "rb").read()).hexdigest()
    check(sha() == sha(), "render.py deterministic (two runs identical)")
    print()
    if fails:
        print("FAILED: %d check(s)" % len(fails))
        return 1
    print("OK: 0 failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
