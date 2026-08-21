"""
Semiconductor supply-chain ticker universe for the AFRED event study.

Organized by structural ROLE (mirrors relationship_type in
Knowledge_graphs.py) rather than a flat list, because Month 2's whole
point is testing whether ring distance / relationship type predicts
abnormal returns -- the role tags ARE the independent variable for
that cross-sectional regression later.

SOURCES:
  - Core semiconductor list (71 tickers): stockanalysis.com industry
    page, pulled live on Aug 20 2026. This is a real, dated, exhaustive
    list of US-exchange-listed semiconductor stocks -- not hand-picked.
  - Equipment / EDA / OSAT / downstream layers: assembled from several
    2026 industry overview articles since those sit outside
    stockanalysis.com's "Semiconductors" industry bucket.

REVIEW NEEDED before Month 2 data pulls:
  1. Market caps under ~$200M (bottom ~15 of the 71) are thinly traded
     -- their daily returns will be noisy and may violate the market
     model's assumptions. Decision made: keep all of them anyway (see
     "DECISIONS LOCKED IN" below).
  2. A few tickers are ADRs for foreign-listed companies (TSM, SKHY,
     ASX, STM, UMC, TSEM) -- these can have different trading-hours
     overlap with the US market, which matters for event-window
     construction. Flag, don't necessarily exclude.
  3. Some 71-list companies are NOT really "chip supply chain" in the
     AFRED sense (e.g. WKEY - digital identity/cybersecurity, FABC -
     unclear, LAES - security chips but tiny/speculative). Sanity-check
     the "other / unclassified" bucket below before using it.
"""

# ── FULL CORE SEMICONDUCTOR INDUSTRY LIST (71 tickers) ─────────────
# Source: stockanalysis.com/stocks/industry/semiconductors/, Aug 20 2026
# Sorted here by role based on known business model. Where role is
# genuinely ambiguous from a ticker/name alone, it's placed in
# "other_unclassified" for manual review rather than guessed.

TICKER_UNIVERSE = {

    # ── FABLESS DESIGNERS ──────────────────────────────────────
    "fabless_designer": [
        "NVDA", "AVGO", "AMD", "ARM", "MRVL", "QCOM", "MPWR", "ALAB",
        "CRDO", "MCHP", "SITM", "LSCC", "SWKS", "RMBS", "QRVO", "SIMO",
        "SLAB", "MXL", "CRUS", "PI", "SYNA", "HIMX", "CEVA", "PXLW",
        "SQNS", "GSIT", "QUIK",
        "CBRS",   # Cerebras -- AI chip designer, fabless
        "SMTC",   # Semtech -- fabless analog/mixed-signal
        "MTSI",   # MACOM -- fabless RF/analog
        "AIP",    # Arteris -- IP/interconnect, closer to fabless design
        "MOBX",   # Mobix Labs -- fabless RF
        "IPWR",   # Ideal Power -- fabless power semis
    ],

    # ── IDMs (design + manufacture in-house) ────────────────────
    "idm": [
        "INTC", "TXN", "ADI", "ON", "MU", "STM", "VSH", "DIOD",
        "ALGM",   # Allegro MicroSystems -- IDM (sensing/power)
        "POWI",   # Power Integrations -- IDM
        "NVTS",   # Navitas -- IDM (GaN power)
        "AOSL",   # Alpha & Omega Semiconductor -- IDM
        "NVEC",   # NVE Corp -- IDM (spintronics)
        "MRAM",   # Everspin -- IDM (MRAM memory)
        "WOLF",   # Wolfspeed -- IDM (SiC power)
        "INDI",   # indie Semiconductor -- fabless-leaning but some IDM elements
        "MX",     # Magnachip -- IDM (Korea-based, US-listed)
        "SKHY",   # SK hynix -- IDM (memory), ADR
    ],

    # ── FOUNDRIES ────────────────────────────────────────────────
    "foundry": [
        "TSM", "UMC", "GFS", "TSEM",  # Tower Semiconductor
        # Samsung Foundry: no clean standalone US ticker -- structural
        # gap, worth noting as a limitation later.
    ],

    # ── OSAT (outsourced assembly & test) ───────────────────────
    "osat": [
        "ASX",    # ASE Technology Holding
        "AMKR",   # Amkor -- verify still trades under this ticker
        "IMOS",   # ChipMOS
    ],

    # ── EQUIPMENT / MATERIALS ────────────────────────────────────
    "equipment_materials": [
        "ASML", "AMAT", "LRCX", "KLAC", "TER", "ENTG", "ACLS", "COHU",
    ],

    # ── EDA / DESIGN SOFTWARE ─────────────────────────────────────
    "eda_design_software": [
        "SNPS", "CDNS",
        # Siemens EDA -- part of Siemens AG, not cleanly US-listed
        # as a pure EDA play. Structural gap, same as equipment.
    ],

    # ── IP LICENSING ──────────────────────────────────────────────
    # ARM is already in fabless_designer above since it both licenses
    # IP and increasingly designs its own chips -- flagging the
    # overlap rather than double-listing.

    # ── OPTICAL / PHOTONICS ───────────────────────────────────────
    "photonics_interconnect": [
        "POET", "LASR", "VLN", "ALMU",  # nLIGHT, Valens, Aeluma
    ],

    # ── SECURITY / SPECIALTY (unclear business model from name
    #    alone -- needs manual review before folding into a role) ──
    "other_unclassified": [
        "LAES", "WKEY", "ICG", "FABC", "GCTS", "LEDS", "PRSO",
    ],

    # ── DOWNSTREAM HYPERSCALER CUSTOMERS ─────────────────────────
    "downstream_hyperscaler": [
        "AAPL", "MSFT", "AMZN", "GOOGL", "META", "ORCL", "DELL",
        "HPE", "SMCI",
    ],

    # ── DOWNSTREAM AUTO / INDUSTRIAL CUSTOMERS ───────────────────
    "downstream_auto_industrial": [
        "TSLA", "F", "GM", "APTV",
    ],
}

# Flat, deduplicated, alphabetically sorted list of every ticker
# across every role -- see chat discussion for how this line works
ALL_TICKERS = sorted({t for group in TICKER_UNIVERSE.values() for t in group})

MARKET_INDEX = "^GSPC"  # S&P 500 -- benchmark for the market model
SECTOR_INDEX = "SOXX"   # iShares Semiconductor ETF -- alternate,
                          # sector-specific benchmark

# ── DECISIONS LOCKED IN (Aug 20 2026) ───────────────────────────
# - No market-cap floor -- keeping all 93 tickers, including thinly
#   traded small caps. Noise in those names is a real property of
#   the sample, not something to filter away pre-emptively -- can
#   always subset later for a robustness check.
# - Downstream layer (hyperscaler + auto/industrial) included from
#   the start, not deferred.
# - Still to verify programmatically (next step, not a judgment
#   call): confirm every ticker actually returns data from the data
#   source before Month 2 work starts, and flag/handle any that don't
#   (AMKR is the one specifically flagged above).