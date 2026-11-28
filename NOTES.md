# news-image-20261127 r5 — NOTES

Build: 28 Nov 2026 ~22:15–23:30 WIB, on Pren's order (20:23 WIB):
"lamun kurang, kalah, utawa butuh perbaikan, langsung perbaiki
kesalahan bari kelemahane, upgrade mning. Terus sampe ntok kuotane."

## Why r5 exists

r4's mock (28 Nov ~23:00–23:45 WIB, GLM 5.3 Flash decider, 10 games
vs fresh live top-5) FAILED the gate honestly: headline mean 0.57, but
substantive-call mean 0.475 (two wins were decided against EMPTY 0-byte
opponent descriptions), Gemini 0.33, no 2-model consensus — DO NOT
SUBMIT r4. Per-game GLM: avicenna 0.45 L, plntky 0.20 L, kiencx 0.80 W,
tarekujjaman 0.80 W (one call vs an empty desc), iamluck 0.60 W (one
call vs an empty desc). Avicenna regressed 0.6→0.45 and plntky
0.55→0.20 vs r3 — both beat us on DESCRIPTION READABILITY.

Core problem: the GLM vision reader garbles ~30–40% of our small text
at 518px sheet width and sometimes describes ONE card instead of the
whole page. Numbers merge with neighbouring text and get misread as
contradictions: "32M"→"3.2M", "65/130"→"654", "6-1"→"6-1-4",
"BEST DAY SINCE OCT 2024"→"DAILY SAYS DAY OCT 2024".

## Fixes in r5 (vs r4) — all from the r4 verdicts + descriptions

1. **Numbers never merge with neighbouring text.** Hairline rule
   between deck and number; number on its OWN line, label BELOW it
   (not beside it). Spelled out where misreadable: "32M"→"32 MILLION
   TONNES", "65/130"→"65 OF 130", "6-1"→"6 TO 1", "€11.6bn"→"11.6
   BILLION EUROS"; "2.5M" keeps its digits but isolated on its own
   line; label "BEST DAY SINCE 2024" (dropped "OCT").
2. **Decks to ONE short line** (~50 chars trio, ~32 chars rows).
   Dropped "Pacific Archer" from the ship deck (the name was misread
   as "Archipelago"); dropped long paraphrase fragments.
3. **Dropped the 8px italic footer sentence** entirely. The red header
   assertion already states the day rule. Footer keeps only "Wires
   read up to 21:00 UTC" + HOW SURE legend + region counts.
4. **Masthead sub in bold sans 15px, shorter** ("Blockade runner ·
   China surge · New Zealand — Friday 27 November 2026"); dateline
   22px bold.
5. **Kept from r4:** the trio (avicenna's, still live top-1, day-pure),
   all 35 verified stories, numbers inside panels, "27 NOV" tags,
   DATE CHECK, UTC strip, map, region bar, status pills.

## Trio — live top-1 consensus at build time

Live top-5 re-fetched 28 Nov ~22:15 WIB (13,974 rows) — SAME five,
same order, same submission IDs as r4's build:
1. avicenna 99.21% (01a2210b-2182-739c-96f7-a9c830ce8210),
2. plntky 99.19% (01a22187-baaf-7490-a367-c4916ed18d52),
3. kiencx 99.17% (01a22145-b7a0-71ef-b3ce-9635d872a0b1),
4. tarekujjaman 99.16% (01a21e71-a3e6-77c5-ac9b-ab6909ac4548),
5. iamluck 99.15% (01a22052-91d2-75b9-a258-29f89ff33af4).
avicenna's trio is day-pure on live verification, so r5 takes it:
(1) US disables ship running Iran blockade — CENTCOM announced Fri
27 Nov (strike Thu, announcement Fri; dated as the 27 Nov
announcement); (2) Chinese shares soar — Fri 27 Nov (Reuters: CSI300
+4.2%, best since Oct 2024); (3) New Zealand count 65 of 130 — final
count published Fri 27 Nov.

## Facts — all first reported 27 Nov 2026

All 35 stories verified live 28 Nov ~20:45–21:10 WIB (r4 build) and
re-checked for r5 (same sources, same day — no story changed):
Reuters, AP, CENTCOM, GOV.UK, UVRI, MotoGP, Chess.com, Adobe, AFP,
Bundestag. Full list with sources in data.py (source per story).

### The trio (drawn, 1–3)

1. **US disables ship running Iran blockade** — GULF OF OMAN.
   CENTCOM announced Fri 27 Nov (AP, published Nov 27 1:15 PM EST):
   aircraft fired precision munitions Thursday at the stern of the
   Palau-flagged vessel in the Gulf of Oman after it departed Bandar
   Abbas; propulsion disabled, crew unharmed. 15th disclosed vessel
   disabled since the blockade began. Blockade has disabled 6 ships
   and redirected 158. Source: US CENTCOM / AP. Number 158 = vessels
   turned back.
2. **Chinese shares soar as Beijing backs markets** — SHANGHAI.
   Fri 27 Nov (Reuters): Shanghai Composite +3.73% to 3,606.49, CSI300
   +4.2% (biggest since Oct 2024), STAR 50 +15% (biggest in 2 years),
   semiconductors +19% (record), Shenzhen +7.24%, ChiNext +11.61%,
   turnover ~¥2 trillion, 5,382 stocks rose. Beijing vowed stronger
   market support (State Council, Premier Li Qiang). Source: Reuters.
   Number +4.2% = CSI300, best day since Oct 2024.
3. **New Zealand count: coalition one short** — WELLINGTON.
   Final count published Fri 27 Nov: National-led bloc 65 of 130
   seats; the kingmaker holds the balance. Source: AP. Number
   65 OF 130.

### Drawn 4–13

4. **UK benefit sites go offline after cyber incident** — LONDON.
   GOV.UK statement published 2026-11-27T08:11:00Z: DWP took Universal
   Credit, PIP, State Pension and Tell Us Once offline; payments
   unaffected; NCSC investigating. Source: GOV.UK. Number 2.5M =
   payments a day, unaffected.
5. **Russia fires 155 drones at Ukraine** — KYIV. Ukrainian Air Force
   08:00 27 Nov: 155 launched (83 jet Shaheds), 110 downed/suppressed,
   strikes at 27 locations. Source: Ukrainian Air Force. Number 155.
6. **Iran says tanker hit mine in Hormuz** — STRAIT OF HORMUZ. IRGC
   Navy via Fars/Anadolu, Fri 27 Nov: tanker exploded after hitting a
   mine north of Ghavam Island, second tanker turned back. NOT
   independently verified, no UKMTO/CENTCOM confirmation — status
   CLAIM. Source: Fars / Anadolu. Number 65% = Hormuz traffic below
   peacetime.
7. **Wall Street caps best week in 19 months** — NEW YORK. S&P 500
   +5.6% for the week ending 27 Nov, best since April 2025 (19
   months), closed 7,297.49 (+1.6% Fri), Nasdaq +6.7%, Dow +5.5%
   (AP 27 Nov). Source: AP. Number +5.6%.
8. **Cult leader guilty over 123 deaths** — MOMBASA. Mombasa court
   Fri 27 Nov found Paul Mackenzie guilty of 123 counts of
   manslaughter (Shakahola), +29 followers incl. his wife; already
   serving 200 years (7 Nov) for murder of 191 incl. 190 children
   (Reuters 27 Nov). Source: Reuters. Number 123.
9. **Top court upholds Quebec's Bill 21** — OTTAWA. Supreme Court of
   Canada Fri 27 Nov largely upheld it (AP: 6 to 1 ruling; 520-page
   decision; one clause on face coverings struck down; notwithstanding
   clause valid). Source: AP / Reuters. Number 6 TO 1.
10. **Germany locks in €11.6bn for Ukraine** — BERLIN. Bundestag
    approved the 2027 budget Fri 27 Nov: €11.612bn for Ukraine, total
    budget €555.94bn, defence ~€139.4bn, 316/317 for vs 260 against.
    (Corrects iamluck's "€5bn" — the €5bn was a separate Wed 25 Nov
    Merz/Zelenskyy pledge.) Source: Bundestag. Number
    11.6 BILLION EUROS.
11. **Kyiv offers Black Sea ceasefire** — KYIV. FM Sybiha announced
    Fri 27 Nov at the "Food from Ukraine" conference; awaiting Moscow's
    response; mediators India/Turkey/Egypt. Also Zelenskyy BBC
    interview Fri 27 Nov, and Ukraine first used a laser weapon to down
    a jet drone (Brave1/AFP 27 Nov). Source: RFE/RL. Number
    32 MILLION TONNES = tonnes shipped under the old deal.
12. **Márquez retires after eighth title** — VALENCIA. Announced Fri
    27 Nov at Valencia FP1 ("This will be my last race in MotoGP"),
    33, eight premier-class titles (record-equalling with Agostini),
    10 titles across classes, 80 premier-class wins, reigning champion
    (MotoGP/USA Today/ESPN 27 Nov). Source: MotoGP. Number 8.
13. **Uganda starts Africa's first mRNA Ebola trial** — ENTEBBE. UVRI
    announced Fri 27 Nov: Africa's first Phase I mRNA trial vs
    Bundibugyo Ebola with Moderna (mRNA-1469-P102), 224 volunteers
    ages 1–65, first test in children; DRC outbreak second-largest on
    record (Reuters 27 Nov). Source: Reuters / UVRI. Number 224.

### ALSO 14–35 (all first reported 27 Nov)

14. Gaza City — Hamas chief's son survives dawn strike (Reuters).
15. New York — Black Friday: $12.9bn online, Adobe FORECASTS (Adobe).
16. Geneva — Gukesh–Sindarov drawn after 60 moves (Chess.com).
17. World — Amazon workers strike in 20+ countries (UNI Global Union).
18. Jakarta — illegal gold-mine flood: 14 dead, 12 missing (Wires).
19. Cairo — driver arrested over tanker fire that killed 31 (Wires).
20. Washington — US envoy: biggest prisoner swap coming soon (Wires).
21. Kyiv — Zelenskyy warns of new mass Russian strike (AP).
22. Brussels — EU loan talks stall; leaders return in December (AP).
23. Kyiv — Ukraine downs jet drone with a laser (AFP).
24. Tehran — Tehran vows to keep Hormuz shut (Reuters).
25. Tehran — Iran claims it retook two seized tankers (Mehr, CLAIM).
26. Beirut — Lebanon proposes UN peacekeepers stay on (AP).
27. Islamabad — Pakistan, Turkey back Saudi against Houthis (AP).
28. Kyiv — Ukrainian children return from Russia (AP).
29. Niamey — gunmen kill 13 Niger guards (AP).
30. Karachi — Pakistan building collapse toll rises to 8 (AP).
31. Sanaa — Houthis say airstrike kills 11 (AP).
32. Rome — UN warns hunger to worsen in 16 hotspots (FAO / WFP).
33. Washington — US trade gap widens to $149.5bn (AP).
34. San Juan — Puerto Ricans march over living costs (AP).
35. Los Angeles — LA schools block Google's AI tools (AP).

### UTC strip (7 beats, all grounded)

- 01:00 NZ count lands: 65 of 130 (14:00 NZDT release).
- 07:00 Shanghai closes: CSI300 +4.2% (15:00 CST close).
- 08:11 DWP takes benefit sites offline (gov.uk 08:11 GMT).
- 09:45 Márquez announces retirement (Valencia FP1, Friday morning).
- 10:00 Iran claims Hormuz mine blast (Friday morning, Fars/Anadolu).
- 18:00 Wall St closes: best week in 19 months (NYSE half-day close
  13:00 ET).
- 20:43 Canada upholds Bill 21 (published 2026-11-27T20:43:00Z).
- Cutoff: "Wires read up to 21:00 UTC".

### DATE CHECK — left out (NOT 27 Nov)

- Kuwait drone strike kills 2 Italians (Thu 26 Nov).
- Thanksgiving storm: 800,000+ without power (Thu 26 Nov).
- UK net migration 77,000 (Thu 26 Nov).
- Serbia sets presidential vote for 27 Dec (Thu 26 Nov).
- Sudan army says it downed an FH-95 drone (Thu 26 Nov).
- Brazil rebukes new US tariff proposals (Wed 26 Nov).

### Regions (35 total, max region 11 = 31.4% < 1/3)

EUROPE 11, M. EAST 7, N. AMERICA 5, AFRICA 4, E. ASIA 2, PACIFIC 1,
S. ASIA 2, LATIN AM. 1, GLOBAL 2. Fields: 11 (WAR, ECONOMY, POLITICS,
TECH, LAW, DIPLOMACY, SPORT, HEALTH, DISASTER, DEFENCE, SOCIETY).
(Region grouping differs slightly from r4 — Pakistan counted as
S. ASIA and Egypt as AFRICA here, both geographic; the bar still
sums to 35 with max 31.4%.)

### Dating discipline

- The trio is the live top-1 consensus AND day-pure (verified live).
- No story is dated by its event date alone: the strike on the
  vessel happened Thursday, but the announcement — the news — is
  Friday; it is dated as the 27 Nov announcement.
- Forecasts are labelled FORECAST (Black Friday $12.9bn). One side's
  word is labelled CLAIM (Hormuz mine, retaken tankers). Nothing is
  presented as confirmed when only one side has said it.
- Two Kyiv pins (stories 5 and 11) share a map location; the map's
  de-collision nudger offsets their badges with leader lines.

## Template checklist (13/13, item 13 = mock gate, pending)

1. Dated masthead — "Friday 27 November 2026" top-left; count line
   "35 STORIES · 11 FIELDS · 9 REGIONS" top-right.
2. Big-number strip — INTENT KEPT, LAYOUT CHANGED: numbers live inside
   their own panels on their own line with the label below (r4 fix,
   r5 hardened with hairline + spelled-out numbers); no separate strip.
3. Consensus trio — avicenna's trio, live top-1 at build time, day-pure.
4. Full dated DATE CHECK — 6 items, all dated, none a lead story.
5. UTC timeline — 7 beats, all grounded.
6. Status pills + HOW SURE legend — CONFIRMED / OFFICIAL / REPORTED /
   CLAIM / FORECAST on every panel and ALSO chip, legend in the footer.
7. Real map with numbered pins — 10 coarse continent outlines, pins
   1–13 with de-collision nudging and leader lines.
8. Region bar — 9 regions, counts sum to 35, max 31.4%.
9. 35 stories, 13 drawn + 22 ALSO, numbered 1–35.
10. Every story dated 27 Nov — "27 NOV" tag on every panel and ALSO row
    + header day-purity assertion in red.
11. Deterministic output — no randomness, no network in render.py.
12. Local check 0 failed — `python3 check.py`.
13. Live-score gate — GLM 5.3 Flash mock vs fresh live top-5, both
    orders + Gemini consensus; PASS = substantive mean ≥0.5, ≥2 models
    agree, 0 failed checks. PENDING at build time.

## Local verification

- `python3 render.py` → entry.png (1024×1024, <1 MiB).
- `python3 check.py` → 0 failed.
- `node main.ts` twice → byte-identical output.
- Viewed entry.png at 1024 and at 512 (half size) before mocking —
  every number unambiguous at half size.

## Mock status

PENDING at build time. Deciding judge: GLM 5.3 Flash via CanTrustAI
(free, the real judge model) with the verbatim RULES.txt instructions,
10 games vs the fresh live top-5 (both orders) + vs r4, plus a Gemini
second opinion. Mock hygiene: verify all 20 description files are
non-empty before trusting any mean; panel launched with `--random 0`.
Do NOT submit without a GLM verdict; if GLM 429s, wait and retry,
never substitute another model as decider.
