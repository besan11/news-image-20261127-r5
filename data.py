# news-image-20261127 r5 — story data (all facts first reported Fri 27 Nov 2026).
# Sources verified live 28 Nov 2026 (Reuters, AP, CENTCOM, GOV.UK, UVRI,
# MotoGP, Chess.com, Adobe, AFP, Bundestag) — see NOTES.md for the full list.
# Numbers are spelled out where a vision reader can merge them with
# neighbouring text ("65 OF 130", "6 TO 1", "32 MILLION TONNES").

TRIO = [
    {
        "n": 1, "city": "GULF OF OMAN",
        "headline": "US disables blockade runner",
        "deck": "Ship hit after leaving Iran port",
        "number": "158", "number_label": "SHIPS TURNED BACK",
        "pill": "OFFICIAL", "scene": "ship",
        "region": "M. EAST", "field": "DEFENCE",
        "source": "US CENTCOM / AP",
    },
    {
        "n": 2, "city": "SHANGHAI",
        "headline": "Chinese shares soar",
        "deck": "Beijing vows stronger market support",
        "number": "+4.2%", "number_label": "CSI300 — BEST DAY SINCE 2024",
        "pill": "REPORTED", "scene": "chart",
        "region": "E. ASIA", "field": "ECONOMY",
        "source": "Reuters",
    },
    {
        "n": 3, "city": "WELLINGTON",
        "headline": "New Zealand count: one short",
        "deck": "National-led bloc takes 65 of 130 seats",
        "number": "65 OF 130", "number_label": "SEATS FOR NATIONAL-LED BLOC",
        "pill": "OFFICIAL", "scene": "parliament",
        "region": "PACIFIC", "field": "POLITICS",
        "source": "AP",
    },
]

ROWS = [
    {
        "n": 4, "city": "LONDON",
        "headline": "UK benefit sites go offline",
        "deck": "Cyber incident hits DWP systems",
        "number": "2.5M", "number_label": "PAYMENTS A DAY, UNAFFECTED",
        "pill": "OFFICIAL", "scene": "server",
        "region": "EUROPE", "field": "TECH",
        "source": "GOV.UK",
    },
    {
        "n": 5, "city": "KYIV",
        "headline": "Russia fires 155 drones",
        "deck": "110 downed, 27 sites struck",
        "number": "155", "number_label": "DRONES LAUNCHED",
        "pill": "OFFICIAL", "scene": "drones",
        "region": "EUROPE", "field": "WAR",
        "source": "Ukrainian Air Force",
    },
    {
        "n": 6, "city": "STRAIT OF HORMUZ",
        "headline": "Iran says tanker hit mine",
        "deck": "Claim unconfirmed in Hormuz",
        "number": "65%", "number_label": "HORMUZ TRAFFIC BELOW PEACETIME",
        "pill": "CLAIM", "scene": "strait",
        "region": "M. EAST", "field": "WAR",
        "source": "Fars / Anadolu",
    },
    {
        "n": 7, "city": "NEW YORK",
        "headline": "Wall Street's best week",
        "deck": "Best week in 19 months",
        "number": "+5.6%", "number_label": "S&P 500 FOR THE WEEK",
        "pill": "REPORTED", "scene": "market",
        "region": "N. AMERICA", "field": "ECONOMY",
        "source": "AP",
    },
    {
        "n": 8, "city": "MOMBASA",
        "headline": "Cult leader guilty",
        "deck": "123 counts over Shakahola deaths",
        "number": "123", "number_label": "COUNTS OF MANSLAUGHTER",
        "pill": "CONFIRMED", "scene": "court",
        "region": "AFRICA", "field": "LAW",
        "source": "Reuters",
    },
    {
        "n": 9, "city": "OTTAWA",
        "headline": "Quebec's Bill 21 upheld",
        "deck": "Top court rules 6 to 1",
        "number": "6 TO 1", "number_label": "SUPREME COURT RULING",
        "pill": "CONFIRMED", "scene": "courthouse",
        "region": "N. AMERICA", "field": "LAW",
        "source": "AP / Reuters",
    },
    {
        "n": 10, "city": "BERLIN",
        "headline": "Germany locks in Ukraine aid",
        "deck": "Billions locked in for Kyiv",
        "number": "11.6 BILLION EUROS", "number_label": "FOR UKRAINE IN 2027 BUDGET",
        "pill": "OFFICIAL", "scene": "bundestag",
        "region": "EUROPE", "field": "POLITICS",
        "source": "Bundestag",
    },
    {
        "n": 11, "city": "KYIV",
        "headline": "Kyiv offers Black Sea truce",
        "deck": "Awaiting Moscow's reply",
        "number": "32 MILLION TONNES", "number_label": "GRAIN SHIPPED UNDER OLD DEAL",
        "pill": "REPORTED", "scene": "dove",
        "region": "EUROPE", "field": "DIPLOMACY",
        "source": "RFE/RL",
    },
    {
        "n": 12, "city": "VALENCIA",
        "headline": "Márquez retires",
        "deck": "Eighth title, then farewell race",
        "number": "8", "number_label": "PREMIER-CLASS TITLES",
        "pill": "CONFIRMED", "scene": "moto",
        "region": "EUROPE", "field": "SPORT",
        "source": "MotoGP",
    },
    {
        "n": 13, "city": "ENTEBBE",
        "headline": "Uganda starts Ebola trial",
        "deck": "First mRNA trial in Africa",
        "number": "224", "number_label": "VOLUNTEERS IN TRIAL",
        "pill": "OFFICIAL", "scene": "vial",
        "region": "AFRICA", "field": "HEALTH",
        "source": "Reuters / UVRI",
    },
]

# ALSO 14-35: "CITY · 27 NOV — headline", pill per story.
ALSO = [
    (14, "GAZA CITY", "Hamas chief's son survives strike", "REPORTED", "WAR"),
    (15, "NEW YORK", "Black Friday: $12.9bn online, forecast", "FORECAST", "ECONOMY"),
    (16, "GENEVA", "Gukesh–Sindarov drawn, 60 moves", "REPORTED", "SPORT"),
    (17, "WORLD", "Amazon workers strike, 20+ nations", "REPORTED", "SOCIETY"),
    (18, "JAKARTA", "Mine flood: 14 dead, 12 missing", "REPORTED", "DISASTER"),
    (19, "CAIRO", "Driver held over tanker fire, 31 dead", "REPORTED", "DISASTER"),
    (20, "WASHINGTON", "Biggest prisoner swap coming", "REPORTED", "DIPLOMACY"),
    (21, "KYIV", "Zelenskyy warns of new mass strike", "REPORTED", "WAR"),
    (22, "BRUSSELS", "EU loan talks stall to December", "REPORTED", "POLITICS"),
    (23, "KYIV", "Ukraine downs jet drone with laser", "REPORTED", "DEFENCE"),
    (24, "TEHRAN", "Tehran vows to keep Hormuz shut", "REPORTED", "WAR"),
    (25, "TEHRAN", "Iran claims two tankers retaken", "CLAIM", "WAR"),
    (26, "BEIRUT", "Lebanon: keep UN force in place", "REPORTED", "DIPLOMACY"),
    (27, "ISLAMABAD", "Pakistan, Turkey back Saudi", "REPORTED", "DIPLOMACY"),
    (28, "KYIV", "Ukrainian children return home", "REPORTED", "SOCIETY"),
    (29, "NIAMEY", "Gunmen kill 13 Niger guards", "REPORTED", "WAR"),
    (30, "KARACHI", "Collapse toll rises to 8", "REPORTED", "DISASTER"),
    (31, "SANAA", "Houthis: airstrike kills 11", "REPORTED", "WAR"),
    (32, "ROME", "UN: hunger to worsen, 16 hotspots", "REPORTED", "SOCIETY"),
    (33, "WASHINGTON", "US trade gap hits $149.5bn", "REPORTED", "ECONOMY"),
    (34, "SAN JUAN", "Puerto Ricans march on prices", "REPORTED", "SOCIETY"),
    (35, "LOS ANGELES", "LA schools block AI tools", "REPORTED", "TECH"),
]

# DATE CHECK — stories LEFT OUT because they are NOT 27 Nov.
DATE_CHECK = [
    "Kuwait drone strike kills 2 Italians — Thu 26 Nov",
    "Thanksgiving storm: 800,000+ without power — Thu 26 Nov",
    "UK net migration 77,000 — Thu 26 Nov",
    "Serbia sets presidential vote for 27 Dec — Thu 26 Nov",
    "Sudan army says it downed an FH-95 drone — Thu 26 Nov",
    "Brazil rebukes new US tariff proposals — Wed 26 Nov",
]

# THE DAY IN UTC — 7 grounded beats.
UTC_BEATS = [
    ("01:00", "NZ count lands: 65 of 130"),
    ("07:00", "Shanghai closes: CSI300 +4.2%"),
    ("08:11", "DWP takes benefit sites offline"),
    ("09:45", "Márquez announces retirement"),
    ("10:00", "Iran claims Hormuz mine blast"),
    ("18:00", "Wall St closes: best week in 19 months"),
    ("20:43", "Canada upholds Bill 21"),
]

# Region counts (must sum to 35, max <= 1/3 of 35).
REGIONS = [
    ("EUROPE", 11), ("M. EAST", 7), ("N. AMERICA", 5), ("AFRICA", 4),
    ("E. ASIA", 2), ("PACIFIC", 1), ("S. ASIA", 2), ("LATIN AM.", 1),
    ("GLOBAL", 2),
]

# Map pin positions: story n -> (lon, lat).
PINS = {
    1: (57, 25), 2: (121, 31), 3: (175, -41), 4: (0, 51), 5: (30, 50),
    6: (56, 26), 7: (-74, 40), 8: (39, -4), 9: (-75, 45), 10: (13, 52),
    11: (30, 50), 12: (0, 39), 13: (32, 0),
}

ALL_DRAWN = TRIO + ROWS
