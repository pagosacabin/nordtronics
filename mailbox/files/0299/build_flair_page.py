#!/usr/bin/env python3
"""0299 — Pocket Conquest board-game-flair restyle.

Applies anchored, single-occurrence edits to pocket-conquest-page/index.html:
parchment/wood palette, illustrated tile treatments (CSS/SVG only), card-style
panels, die faces on combat rolls, round-robin flavour lines for turn/combat/
treasure/tech/barbarian-reveal events, and display of bridge move comments when
the Juno reply carries one.

Every anchor is asserted to occur exactly once, so a no-match fails loudly
instead of silently leaving v1.1 behaviour in place. No rule changes: only
string/log/visual layers are touched, plus the two flavour hooks.

Usage: python3 build_flair_page.py <path/to/index.html>
"""
import sys, pathlib

path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else
                    "/home/astroboy/wt/0299/pocket-conquest-page/index.html")
src = path.read_text(encoding="utf-8")
edits = 0


def apply(anchor, new, label=""):
    global src, edits
    n = src.count(anchor)
    if n != 1:
        raise SystemExit(f"ANCHOR {label or anchor[:60]!r} occurs {n} times (need 1)")
    src = src.replace(anchor, new, 1)
    edits += 1


# ---------------------------------------------------------------- palette ---
OLD_ROOT = """      :root {
        --bg: #eceee8;
        --panel: #f7f7f2;
        --panel-2: #e2e5da;
        --ink: #20261f;
        --ink-soft: #4c554b;
        --line: #c3c9bb;
        --nord: #2b5ea7;
        --nord-dark: #1d4479;
        --ember: #b23a26;
        --ember-dark: #8c2b1b;
        --neutral: #6d6a5e;
        --gold: #a97b12;
        --tile-plains: #dde3cb;
        --tile-hills: #c2cda9;
        --tile-town: #ecd9ab;
        --tile-cap-nord: #b9cfe8;
        --tile-cap-ember: #efc4b6;
        --tile-empty: #dde3cb;
        --sel: #a97b12;
        --reach: #5c7a3d;
        --danger: #b23a26;
        --btn: #2f3b2c;
        --btn-ink: #f4f4ec;
        --shadow: 0 1px 3px rgba(30, 38, 31, .18);
      }"""
NEW_ROOT = """      /* 0299 board-game flavour: parchment paper, ink, and a wooden
         table. Everything is drawn in CSS and inline SVG — the page stays a
         single static file with no images and no new dependencies. */
      :root {
        --bg: #e6d5b2;
        --bg-deep: #d5bd93;
        --panel: #f8eed7;
        --panel-2: #ecdbb6;
        --ink: #33261a;
        --ink-soft: #6b5436;
        --tile-ink: #46351c;
        --line: #c9ae84;
        --rule: #a9855a;
        --nord: #2b5ea7;
        --nord-dark: #1d4479;
        --ember: #b23a26;
        --ember-dark: #8c2b1b;
        --neutral: #6d6a5e;
        --gold: #a97b12;
        --tile-plains: #d9d6a2;
        --tile-hills: #c0c28b;
        --tile-town: #e9ca8e;
        --tile-cap-nord: #b7c9e1;
        --tile-cap-ember: #e6b4a2;
        --tile-empty: #d9d6a2;
        --wood-1: #7d4f27;
        --wood-2: #5b3818;
        --wood-3: #3f2510;
        --sel: #a97b12;
        --reach: #4f7a34;
        --danger: #b23a26;
        --btn: #3f4b35;
        --btn-ink: #faf4e2;
        --shadow: 0 1px 2px rgba(60, 40, 18, .22);
        --card-shadow: 0 2px 0 rgba(255, 253, 244, .7) inset, 0 3px 8px rgba(70, 48, 20, .22);
      }"""
apply(OLD_ROOT, NEW_ROOT, "palette")

OLD_DARK = """          --bg: #14181a;
          --panel: #1e2422;
          --panel-2: #262d2a;
          --ink: #e8eae2;
          --ink-soft: #a9b3a6;
          --line: #3a423c;
          --nord: #6ea3e0;
          --nord-dark: #9dbde8;
          --ember: #e07a5f;
          --ember-dark: #eba28c;
          --neutral: #a39f8f;
          --gold: #e0b64f;
          --tile-plains: #2c3524;
          --tile-hills: #39452c;
          --tile-town: #4a3d20;
          --tile-cap-nord: #274a75;
          --tile-cap-ember: #6e3222;
          --tile-empty: #2c3524;
          --sel: #e0b64f;
          --reach: #9dc06e;
          --btn: #d8dccb;
          --btn-ink: #1c211a;
          --shadow: 0 1px 3px rgba(0, 0, 0, .5);"""
NEW_DARK = """          --bg: #17120c;
          --bg-deep: #100c08;
          --panel: #241c13;
          --panel-2: #2f2518;
          --ink: #f0e6d2;
          --ink-soft: #c0ab89;
          --tile-ink: #efe1c2;
          --line: #4c3c26;
          --rule: #6a5233;
          --nord: #6ea3e0;
          --nord-dark: #9dbde8;
          --ember: #e07a5f;
          --ember-dark: #eba28c;
          --neutral: #a39f8f;
          --gold: #e0b64f;
          --tile-plains: #3a3a22;
          --tile-hills: #42452a;
          --tile-town: #4d3d1e;
          --tile-cap-nord: #274a75;
          --tile-cap-ember: #6e3222;
          --tile-empty: #3a3a22;
          --wood-1: #4a2e16;
          --wood-2: #33200f;
          --wood-3: #1f1308;
          --sel: #e0b64f;
          --reach: #9dc06e;
          --btn: #d8cba6;
          --btn-ink: #1c170f;
          --shadow: 0 1px 3px rgba(0, 0, 0, .5);
          --card-shadow: 0 2px 0 rgba(255, 240, 210, .06) inset, 0 3px 8px rgba(0, 0, 0, .55);"""
apply(OLD_DARK, NEW_DARK, "dark palette")

# ---------------------------------------------------------- page surface ---
OLD_BODY = """      body {
        background: var(--bg);
        color: var(--ink);
        font-family: "Source Sans 3", -apple-system, "Segoe UI", sans-serif;
        -webkit-tap-highlight-color: transparent;
      }"""
NEW_BODY = """      body {
        background:
          radial-gradient(ellipse at 50% -10%, rgba(255, 249, 232, .55), transparent 60%),
          repeating-linear-gradient(90deg, rgba(120, 90, 50, .05) 0 2px, transparent 2px 5px),
          repeating-linear-gradient(0deg, rgba(120, 90, 50, .04) 0 2px, transparent 2px 6px),
          linear-gradient(var(--bg), var(--bg-deep));
        color: var(--ink);
        font-family: "Source Sans 3", -apple-system, "Segoe UI", sans-serif;
        -webkit-tap-highlight-color: transparent;
      }"""
apply(OLD_BODY, NEW_BODY, "body")

OLD_H1 = """      h1 {
        font-family: "Marcellus", Georgia, serif;
        font-size: 1.55rem; letter-spacing: .04em; margin: 6px 0 2px; font-weight: 400;
      }
      .sub { color: var(--ink-soft); font-size: .92rem; margin: 0 0 10px; }"""
NEW_H1 = """      h1 {
        font-family: "Marcellus", Georgia, serif;
        font-size: 1.7rem; letter-spacing: .05em; margin: 6px 0 2px; font-weight: 400;
        text-shadow: 0 1px 0 rgba(255, 252, 240, .8);
      }
      h1 .crest { color: var(--gold); font-size: 1.05rem; vertical-align: 2px; margin-left: 6px; }
      .sub { color: var(--ink-soft); font-size: .92rem; margin: 0 0 10px; max-width: 46ch; }"""
apply(OLD_H1, NEW_H1, "h1")

# --------------------------------------------------------------- cards -----
OLD_SCORE = """      .score { display: grid; grid-template-columns: 1fr auto 1fr; gap: 8px; align-items: stretch; margin-bottom: 10px; }
      .side {
        background: var(--panel); border: 1px solid var(--line); border-radius: 10px;
        padding: 8px 10px; box-shadow: var(--shadow);
      }"""
NEW_SCORE = """      .score { display: grid; grid-template-columns: 1fr auto 1fr; gap: 8px; align-items: stretch; margin-bottom: 10px; }
      .side {
        position: relative;
        background: linear-gradient(var(--panel), var(--panel-2));
        border: 1px solid var(--rule); border-radius: 8px;
        padding: 8px 10px; box-shadow: var(--card-shadow);
      }
      .side::after {
        content: ""; position: absolute; inset: 3px; border: 1px solid rgba(150, 120, 70, .28);
        border-radius: 5px; pointer-events: none;
      }
      .side.nord { border-top: 3px solid var(--nord); }
      .side.ember { border-top: 3px solid var(--ember); }"""
apply(OLD_SCORE, NEW_SCORE, "score cards")

# --------------------------------------------------------------- board -----
OLD_BOARD = """      /* Board */
      .board-frame { background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 8px; box-shadow: var(--shadow); }
      .colheads, .board { display: grid; grid-template-columns: repeat(var(--cols, 7), 1fr); gap: 5px; }
      .colheads { margin: 0 2px 4px; }
      .colheads span { text-align: center; font-size: .75rem; font-weight: 700; color: var(--ink-soft); letter-spacing: .1em; }
      .board { }
      .tile {
        position: relative; aspect-ratio: 1 / 1.02; border-radius: 8px; border: 1px solid var(--line);
        background: var(--tile-plains); color: var(--ink); padding: 3px; cursor: pointer;
        display: flex; flex-direction: column; align-items: center; justify-content: space-between;
        min-height: 52px; overflow: hidden; text-align: center;
      }
      .tile .coord { position: absolute; top: 2px; left: 5px; font-size: .6rem; font-weight: 700; color: var(--ink-soft); letter-spacing: .03em; }
      .tile .glyph { margin-top: 12px; line-height: 0; opacity: .85; }
      .tile .glyph svg { width: 20px; height: 20px; }
      .tile .tname { font-size: .52rem; font-weight: 700; letter-spacing: 0; line-height: 1.05; color: var(--ink-soft); max-width: 100%; }
      .tile.treasure { border: 2px dashed var(--gold); }
      .tile .glyph.treasure-glyph { color: var(--gold); opacity: 1; }
      .tile.hills { background: var(--tile-hills); }
      .tile.town { background: var(--tile-town); }
      .tile.cap-nord { background: var(--tile-cap-nord); }
      .tile.cap-ember { background: var(--tile-cap-ember); }
      .tile.owned-nord { box-shadow: inset 0 0 0 2px var(--nord); }
      .tile.owned-ember { box-shadow: inset 0 0 0 2px var(--ember); }
      .tile.owned-neutral { box-shadow: inset 0 0 0 2px var(--neutral); }
      .tile.selected { outline: 3px solid var(--sel); outline-offset: -1px; z-index: 2; }
      .tile.reachable { outline: 2px dashed var(--reach); outline-offset: -3px; }
      .tile .armies {
        position: absolute; top: 3px; right: 3px; min-width: 22px; height: 22px; padding: 0 5px;
        border-radius: 999px; display: flex; align-items: center; justify-content: center;
        font-weight: 700; font-size: .82rem; color: #fff; background: var(--neutral);
      }
      .tile .armies.nord { background: var(--nord); }
      .tile .armies.ember { background: var(--ember); }
      .tile .armies.neutral { background: var(--neutral); }
      .tile .militia { position: absolute; top: 3px; right: 3px; padding: 0 4px; border-radius: 999px; font-size: .66rem; font-weight: 700; color: var(--ink); background: var(--panel); border: 1px solid var(--line); }
      .tile .armies.stacked { top: 27px; }
      .tile.town .glyph { margin-top: 18px; }
      .verline { margin: -4px 0 12px; font-size: .84rem; color: var(--ink-soft); letter-spacing: .02em; }
      .verline b { color: var(--ink); font-size: .95rem; }
      .tile .ready { position: absolute; top: 16px; left: 5px; width: 8px; height: 8px; border-radius: 50%; background: var(--reach); border: 1.5px solid var(--panel); }
      .tile.fog { background: repeating-linear-gradient(45deg, #2c2a26, #2c2a26 6px, #35322d 6px, #35322d 12px); box-shadow: inset 0 0 0 2px #4a463f; }
      .tile.fog .glyph, .tile.fog .tname, .tile.fog .armies, .tile.fog .militia, .tile.fog .ready { display: none; }
      .tile.fog .fogmark { font-size: 1.1rem; font-weight: 800; color: #8d877c; margin-top: 14px; }
      .tile .barb { position: absolute; bottom: 3px; left: 3px; padding: 0 4px; border-radius: 4px; font-size: .64rem; font-weight: 800; color: #fff; background: #8a1f1f; border: 1px solid #4d0f0f; }
      .tile .barb.camp { background: #5c1414; border-style: dashed; }
      .tile:disabled { cursor: default; opacity: 1; }"""
NEW_BOARD = """      /* Board — a wooden table with inlaid tiles. The frame is the board
         game's edge; the board itself is the felt it sits on. */
      .board-frame {
        position: relative;
        background:
          repeating-linear-gradient(93deg, rgba(0, 0, 0, .10) 0 2px, transparent 2px 13px),
          repeating-linear-gradient(87deg, rgba(255, 240, 200, .05) 0 1px, transparent 1px 9px),
          linear-gradient(100deg, var(--wood-1), var(--wood-2) 55%, var(--wood-1));
        border: 2px solid var(--wood-3); border-radius: 12px; padding: 9px;
        box-shadow: inset 0 0 0 1px rgba(255, 232, 190, .22), 0 4px 10px rgba(45, 28, 10, .35);
      }
      .colheads, .board { display: grid; grid-template-columns: repeat(var(--cols, 7), 1fr); gap: 5px; }
      .colheads { margin: 0 2px 5px; }
      .colheads span { text-align: center; font-size: .75rem; font-weight: 700; color: #f4e3c0; letter-spacing: .1em; text-shadow: 0 1px 0 rgba(0, 0, 0, .45); }
      .board {
        background: rgba(35, 22, 8, .22);
        border-radius: 7px; padding: 4px;
        box-shadow: inset 0 0 6px rgba(0, 0, 0, .35);
      }
      .tile {
        position: relative; aspect-ratio: 1 / 1.02; border-radius: 6px;
        border: 1px solid rgba(96, 72, 38, .55);
        background-color: var(--tile-plains);
        color: var(--ink); padding: 3px; cursor: pointer;
        display: flex; flex-direction: column; align-items: center; justify-content: space-between;
        min-height: 52px; overflow: hidden; text-align: center;
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, .55), inset 0 -2px 3px rgba(90, 65, 30, .14), 0 1px 2px rgba(0, 0, 0, .25);
        transition: transform .08s ease-out;
      }
      .tile:active:not(:disabled) { transform: translateY(1px); }
      /* Tile art: layered CSS texture per terrain, so each reads at a glance. */
      .tile.plains {
        background-image:
          repeating-linear-gradient(112deg, rgba(86, 104, 48, .13) 0 1px, transparent 1px 6px),
          repeating-linear-gradient(68deg, rgba(86, 104, 48, .09) 0 1px, transparent 1px 9px),
          radial-gradient(ellipse at 30% 15%, rgba(255, 255, 230, .45), transparent 60%);
      }
      .tile.hills {
        background-image:
          repeating-radial-gradient(ellipse 90% 60% at 50% 118%, rgba(64, 78, 34, .30) 0 2px, transparent 3px 9px),
          linear-gradient(160deg, rgba(255, 255, 235, .35), rgba(70, 84, 40, .10));
      }
      .tile.town {
        background-image:
          repeating-linear-gradient(45deg, rgba(150, 105, 45, .14) 0 3px, transparent 3px 7px),
          radial-gradient(circle at 50% 105%, rgba(255, 244, 210, .55), transparent 62%);
      }
      .tile.cap-nord, .tile.cap-ember {
        background-image:
          repeating-conic-gradient(from 0deg at 50% 45%, rgba(255, 255, 255, .22) 0 11deg, transparent 11deg 22deg),
          linear-gradient(180deg, rgba(255, 255, 255, .28), rgba(60, 50, 30, .06));
      }
      .tile.treasure {
        background-image:
          radial-gradient(circle at 68% 26%, rgba(255, 216, 120, .65), transparent 58%),
          repeating-linear-gradient(45deg, rgba(169, 123, 18, .12) 0 2px, transparent 2px 7px);
      }
      .tile.treasure { border: 2px dashed var(--gold); }
      .tile .coord { position: absolute; top: 2px; left: 5px; font-size: .6rem; font-weight: 700; color: var(--tile-ink); letter-spacing: .03em; text-shadow: 0 1px 0 rgba(255, 255, 240, .5); }
      .tile .glyph { position: relative; z-index: 1; margin-top: 24px; line-height: 0; opacity: .95; filter: drop-shadow(0 1px 0 rgba(255, 255, 235, .45)); }
      .tile .glyph svg { width: 22px; height: 22px; }
      .tile .tname:empty { display: none; }
      .tile .tname { position: relative; z-index: 1; margin-top: auto; margin-bottom: 1px; font-size: .52rem; font-weight: 700; letter-spacing: 0; line-height: 1.05; color: var(--tile-ink); max-width: 100%; }
      .tile .glyph.treasure-glyph { color: var(--gold); opacity: 1; }
      .tile.hills { background-color: var(--tile-hills); }
      .tile.town { background-color: var(--tile-town); }
      .tile.cap-nord { background-color: var(--tile-cap-nord); }
      .tile.cap-ember { background-color: var(--tile-cap-ember); }
      .tile.owned-nord { box-shadow: inset 0 0 0 2px var(--nord), 0 1px 2px rgba(0, 0, 0, .25); }
      .tile.owned-ember { box-shadow: inset 0 0 0 2px var(--ember), 0 1px 2px rgba(0, 0, 0, .25); }
      .tile.owned-neutral { box-shadow: inset 0 0 0 2px var(--neutral), 0 1px 2px rgba(0, 0, 0, .25); }
      .tile.selected { outline: 3px solid var(--sel); outline-offset: -1px; z-index: 2; }
      .tile.reachable { outline: 2px dashed var(--reach); outline-offset: -3px; }
      /* Army / militia counters read as wooden chits, not UI chips. */
      .tile .armies {
        position: absolute; top: 3px; right: 3px; min-width: 22px; height: 22px; padding: 0 5px;
        border-radius: 50%; display: flex; align-items: center; justify-content: center;
        font-weight: 700; font-size: .82rem; color: #fff; background: var(--neutral);
        border: 1px solid rgba(0, 0, 0, .35);
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, .35), 0 1px 2px rgba(0, 0, 0, .3);
      }
      .tile .armies.nord { background: var(--nord); }
      .tile .armies.ember { background: var(--ember); }
      .tile .armies.neutral { background: var(--neutral); }
      .tile .militia {
        position: absolute; top: 3px; right: 3px; padding: 0 4px; border-radius: 999px;
        font-size: .66rem; font-weight: 700; color: var(--ink);
        background: var(--panel); border: 1px solid var(--rule);
        box-shadow: 0 1px 1px rgba(0, 0, 0, .2);
      }
      .tile .armies.stacked { top: 27px; }
      .tile.town .glyph { margin-top: 26px; }
      .verline { margin: -4px 0 12px; font-size: .84rem; color: var(--ink-soft); letter-spacing: .02em; }
      .verline b { color: var(--ink); font-size: .95rem; }
      .tile .ready { position: absolute; top: 16px; left: 5px; width: 8px; height: 8px; border-radius: 50%; background: var(--reach); border: 1.5px solid var(--panel); }
      /* Unrevealed: an unrolled edge of the map, dark ink wash and a compass
         rose, not a plain hatch. */
      .tile.fog {
        background-color: #2e2a23;
        background-image:
          repeating-linear-gradient(45deg, rgba(255, 240, 200, .05) 0 6px, transparent 6px 12px),
          radial-gradient(circle at 50% 45%, rgba(150, 138, 112, .30), transparent 62%);
        border-color: #1d1a14;
        box-shadow: inset 0 0 0 2px #4a463f, inset 0 0 12px rgba(0, 0, 0, .6);
      }
      .tile.fog .glyph, .tile.fog .tname, .tile.fog .armies, .tile.fog .militia, .tile.fog .ready { display: none; }
      .tile.fog .fogmark { font-size: 1.1rem; font-weight: 800; color: #b8a888; margin-top: 14px; opacity: .8; }
      .tile .barb {
        position: absolute; bottom: 3px; left: 3px; padding: 0 4px; border-radius: 4px;
        display: inline-flex; align-items: center; gap: 3px;
        font-size: .64rem; font-weight: 800; color: #fff; background: #8a1f1f;
        border: 1px solid #4d0f0f; box-shadow: 0 1px 2px rgba(0, 0, 0, .35);
      }
      .tile .barb svg { width: 10px; height: 10px; }
      .tile .barb.camp { background: #5c1414; border-style: dashed; }
      .tile .barb .blwrap, .tile .barb .bl { white-space: nowrap; }
      /* The badge owns the bottom-left corner, so the name steps aside rather
         than printing through it (it still reads in the tile panel on tap). */
      .tile:has(.barb) .tname { display: none; }
      /* A garrisoned town shows two counters in the same corner; the numbers
         win there and the illustration steps out, at every width. */
      .tile:has(.armies.stacked) .glyph { display: none; }
      /* The legend sits on the wood, not on a panel: light ink so it reads at
         3:1 or better against --wood-1/--wood-2. */
      .board-frame .legend { color: #f0e0bf; }
      .board-frame .legend b { color: #fff8e8; }
      /* Narrow phones: a 7x7 tile is ~50 px, so the barbarian badge drops the
         word "camp" (the dashed border and the legend still say it), the
         illustration tightens up, and the town label keeps its 1 px of room. */
      @media (max-width: 560px) {
        /* A 51 px tile holds a coord, one 16 px illustration and one 18 px
           counter — nothing else. The illustration stays (terrain and relic
           type stay legible), counters shrink, and the name steps aside on an
           occupied tile; it reads in the tile panel on tap. */
        .tile .barb .bl { display: none; }
        .tile .glyph svg { width: 16px; height: 16px; }
        .tile .glyph, .tile.town .glyph { margin-top: 24px; }
        .tile .armies, .tile .militia { min-width: 18px; height: 18px; font-size: .7rem; }
        .tile .armies.stacked { top: 23px; }
        .tile:has(.armies) .tname, .tile:has(.militia) .tname { display: none; }
        .tile:has(.barb) .glyph { display: none; }
        .tile .tname { font-size: .48rem; line-height: 1; }
      }
      .tile:disabled { cursor: default; opacity: 1; }"""
apply(OLD_BOARD, NEW_BOARD, "board")

# -------------------------------------------------------------- panels -----
OLD_PANEL = """      /* Panels */
      .panel { background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 12px; margin-top: 10px; box-shadow: var(--shadow); }
      .panel h3 { font-family: "Marcellus", Georgia, serif; font-weight: 400; margin: 0 0 6px; font-size: 1.05rem; letter-spacing: .02em; }"""
NEW_PANEL = """      /* Panels — card stock with a ruled inner keyline, like the game's
         reference cards. */
      .panel {
        position: relative;
        background:
          repeating-linear-gradient(90deg, rgba(150, 120, 70, .04) 0 2px, transparent 2px 5px),
          linear-gradient(var(--panel), var(--panel-2));
        border: 1px solid var(--rule); border-radius: 8px; padding: 12px; margin-top: 10px;
        box-shadow: var(--card-shadow);
      }
      .panel::after {
        content: ""; position: absolute; inset: 4px; border: 1px solid rgba(150, 120, 70, .26);
        border-radius: 5px; pointer-events: none;
      }
      .panel > * { position: relative; z-index: 1; }
      .panel h3 {
        font-family: "Marcellus", Georgia, serif; font-weight: 400; margin: 0 0 6px; font-size: 1.05rem;
        letter-spacing: .03em; text-transform: none;
        border-bottom: 1px solid rgba(150, 120, 70, .3); padding-bottom: 3px;
      }"""
apply(OLD_PANEL, NEW_PANEL, "panels")

# ----------------------------------------------------------------- log -----
OLD_LOG = """      /* Log */
      .log { max-height: 260px; overflow-y: auto; display: flex; flex-direction: column; gap: 0; }
      .log div { padding: 5px 2px; border-bottom: 1px solid var(--line); font-size: .88rem; line-height: 1.35; }
      .log div:last-child { border-bottom: none; }
      .log .lt { color: var(--ink-soft); font-size: .74rem; font-weight: 700; letter-spacing: .05em; text-transform: uppercase; display: block; }
      .log .battle { background: color-mix(in srgb, var(--danger) 7%, transparent); }
      .log .gold { color: var(--gold); font-weight: 700; }"""
NEW_LOG = """      /* Log — a scroll of card entries. Combat rolls show real die faces. */
      .log { max-height: 280px; overflow-y: auto; display: flex; flex-direction: column; gap: 0; }
      .log div { padding: 5px 2px; border-bottom: 1px solid rgba(150, 120, 70, .28); font-size: .88rem; line-height: 1.35; }
      .log div:last-child { border-bottom: none; }
      .log .lt { color: var(--ink-soft); font-size: .74rem; font-weight: 700; letter-spacing: .05em; text-transform: uppercase; display: block; }
      .log .battle { background: color-mix(in srgb, var(--danger) 8%, transparent); border-left: 3px solid var(--danger); padding-left: 6px; }
      .log .gold { color: var(--gold); font-weight: 700; }
      .log .flavor {
        font-family: "Marcellus", Georgia, serif; font-style: italic; font-size: .9rem;
        color: var(--ink-soft); border-left: 3px solid rgba(169, 123, 18, .45);
        padding-left: 8px; background: color-mix(in srgb, var(--gold) 5%, transparent);
      }
      .log .comment {
        font-style: italic; border-left: 3px solid var(--nord); padding-left: 8px;
        background: color-mix(in srgb, var(--nord) 7%, transparent);
      }
      .log .comment .lt { color: var(--nord-dark); }
      /* Die faces: an inline SVG with pips, drawn in the page. */
      .die {
        display: inline-flex; width: 19px; height: 19px; vertical-align: -4px; margin: 0 1px;
        border-radius: 4px; background: #fdf8ec; border: 1px solid #8a6a3a;
        box-shadow: inset 0 -1px 0 rgba(0, 0, 0, .18), 0 1px 1px rgba(0, 0, 0, .28);
      }
      .die svg { width: 100%; height: 100%; display: block; }
      .log > div:first-child .die { animation: die-tumble .5s ease-out both; }
      @keyframes die-tumble {
        0% { transform: rotate(-16deg) scale(.82); }
        55% { transform: rotate(9deg) scale(1.06); }
        100% { transform: none; }
      }
      @media (prefers-reduced-motion: reduce) { .log > div:first-child .die { animation: none; } }
      /* Dark mode: the light-mode "letterpress" shadows become halos, and the
         treasure glow is too hot, so both are toned down here. */
      @media (prefers-color-scheme: dark) {
        h1 { text-shadow: none; }
        .tile .coord, .tile .glyph { text-shadow: none; filter: none; }
        .tile.treasure {
          background-image:
            radial-gradient(circle at 68% 26%, rgba(255, 216, 120, .20), transparent 58%),
            repeating-linear-gradient(45deg, rgba(169, 123, 18, .10) 0 2px, transparent 2px 7px);
        }
        .board-frame .legend { color: #ddcdad; }
        .board-frame .legend b { color: #f7eedb; }
      }"""
apply(OLD_LOG, NEW_LOG, "log")

# ---------------------------------------------------------------- glyphs ---
OLD_GLYPH = """var GLYPH = {
  hills: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M3 19 L10 7 L14 13 L17 9 L21 19 Z"/></svg>',
  town: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M4 20 V10 L12 4 L20 10 V20 Z"/><path d="M10 20 V14 H14 V20"/></svg>',
  capital: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 3 L14.2 9.2 L20.8 9.5 L15.7 13.5 L17.3 20 L12 16.4 L6.7 20 L8.3 13.5 L3.2 9.5 L9.8 9.2 Z"/></svg>',
  treasureGold: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="8"/><path d="M12 6.5v11M15 9.3c-.6-.9-1.7-1.4-3-1.4-1.7 0-3 .8-3 1.9 0 2.7 6 1.4 6 3.5 0 1.1-1.3 1.9-3 1.9-1.3 0-2.4-.5-3-1.4"/></svg>',
  treasureArmies: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="7" r="3.2"/><path d="M5 20v-2.5A5.5 5.5 0 0 1 10.5 12h3A5.5 5.5 0 0 1 19 17.5V20"/></svg>',
  relicAttack: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 11V4"/><path d="M8.8 6.5L12 3l3.2 3.5"/><path d="M6.5 13.5h11"/><path d="M12 13.5V19"/><circle cx="12" cy="20.6" r="1.1" fill="currentColor" stroke="none"/></svg>',
  relicDefense: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M12 3l7 2.8v6.1c0 4.4-2.9 7.4-7 9.1-4.1-1.7-7-4.7-7-9.1V5.8Z"/></svg>'
};"""
NEW_GLYPH = """/* 0299: illustrated tile marks. Still plain inline SVG (no images, no
   dependencies); each terrain reads at a glance at 24 px. */
var GLYPH = {
  hills: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M2 20 L8.5 6.5 L13 14 L16.5 8.5 L22 20 Z" fill="currentColor" fill-opacity=".16"/><path d="M8.5 6.5 L9.8 10.4 M16.5 8.5 L15.6 11.6"/><path d="M2 20h20"/></svg>',
  town: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"><path d="M3 20v-6.5l3.4-3 3.4 3V20" fill="currentColor" fill-opacity=".14"/><path d="M10.4 20v-8l4-3.4 4 3.4V20" fill="currentColor" fill-opacity=".2"/><path d="M17.8 20v-5.4l2-1.7 2 1.7V20" fill="currentColor" fill-opacity=".12"/><path d="M2 20h20"/><path d="M12 16.2h1.6v3.8H12z" fill="currentColor"/></svg>',
  capital: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"><path d="M5 20V9l3-2v13" fill="currentColor" fill-opacity=".2"/><path d="M16 20V9l3-2v13" fill="currentColor" fill-opacity=".2"/><path d="M9 20V6l3-3 3 3v14" fill="currentColor" fill-opacity=".26"/><path d="M2 20h20"/><path d="M11.2 11.5h1.6v2.4h-1.6z" fill="currentColor"/><path d="M12 3v-1.2"/></svg>',
  treasureGold: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"><path d="M3.5 10.5h17V19a1 1 0 0 1-1 1h-15a1 1 0 0 1-1-1Z" fill="currentColor" fill-opacity=".18"/><path d="M4.5 10.5V8a1 1 0 0 1 1-1h13a1 1 0 0 1 1 1v2.5"/><path d="M10.2 12.6h3.6v3.2h-3.6z" fill="currentColor" fill-opacity=".55"/><path d="M6 4.5l1.6 2.4M18 4.5l-1.6 2.4"/></svg>',
  treasureArmies: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3.5v11"/><path d="M9 6.5h6l-3-3z" fill="currentColor"/><path d="M8.5 20.5v-2.2a3.5 3.5 0 0 1 7 0v2.2" fill="currentColor" fill-opacity=".2"/><path d="M4.5 20.5v-1.6a2.6 2.6 0 0 1 3.2-2.5M19.5 20.5v-1.6a2.6 2.6 0 0 0-3.2-2.5"/></svg>',
  relicAttack: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"><path d="M5 19l9.5-9.5" /><path d="M12.5 4.5L19 11l-2.2 2.2L10.3 6.7Z" fill="currentColor" fill-opacity=".22"/><path d="M4 20l2.6-.6.6-2.6-2.6.6z" fill="currentColor"/><path d="M8.6 12.4l3 3"/></svg>',
  relicDefense: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"><path d="M12 2.8l7.4 3v6.4c0 4.6-3.1 7.8-7.4 9.5-4.3-1.7-7.4-4.9-7.4-9.5V5.8Z" fill="currentColor" fill-opacity=".16"/><path d="M8.6 12.1l2.4 2.4 4.4-4.6"/></svg>',
  /* 0299: the barbarian mark lives in BARB_ICON below — it is drawn inside
     the badge, where it needs its own stroke, not in the tile glyph slot. */
};
var BARB_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5L3 20.5h18Z" fill="currentColor" fill-opacity=".5"/><path d="M12 11.5V20.5" stroke="currentColor" stroke-width="2"/></svg>';"""
apply(OLD_GLYPH, NEW_GLYPH, "glyphs")

# ------------------------------------------------- dice + flavour helpers ---
OLD_TREASUREFN = """function treasureGlyph(t) {"""
NEW_DICE = """/* A die face as inline SVG: nine pip slots, the rolled face's pips filled.
   0299: the assault log draws the actual roll instead of printing a number. */
var PIP_SLOTS = {
  1: [[1, 1]],
  2: [[0, 0], [2, 2]],
  3: [[0, 0], [1, 1], [2, 2]],
  4: [[0, 0], [2, 0], [0, 2], [2, 2]],
  5: [[0, 0], [2, 0], [1, 1], [0, 2], [2, 2]],
  6: [[0, 0], [2, 0], [0, 1], [2, 1], [0, 2], [2, 2]]
};
function dieFace(n) {
  var face = PIP_SLOTS[n] || PIP_SLOTS[1];
  var pips = face.map(function (p) {
    return '<circle cx="' + (4 + p[0] * 8) + '" cy="' + (4 + p[1] * 8) + '" r="2.1" fill="#3a2d1c"/>';
  }).join("");
  return '<span class="die" data-face="' + n + '" aria-label="die roll ' + n +
    '" role="img"><svg viewBox="0 0 24 24">' + pips + '</svg></span>';
}

/* Flavour lines (0299). Short, sassy, round-robin per event kind. They are
   colour only: no line states a rule, a number or a modifier, so nothing here
   can contradict rules.md or change how the game plays. {side} is the side the
   line is about. */
var FLAVOR = {
  turn: [
    "The drums pick up — {side} takes the field.",
    "A crow crosses the board and settles on {side}'s banner.",
    "{side} counts the day's takings and sharpens what needs sharpening.",
    "Dust on the road: {side} is on the move again."
  ],
  combatWin: [
    "The line breaks, and somewhere a cook drops a ladle.",
    "Shields up, shields down — the field belongs to {side}.",
    "A short, ugly scuffle. Then the banner goes up."
  ],
  combatHold: [
    "The defenders dig in and the assault falters.",
    "Not today: the wall holds, and the attackers bleed for it.",
    "A grim round. The attackers pull back to count their living."
  ],
  treasure: [
    "Buried coin, still cold from the ground.",
    "The chest creaks open. Somebody whistles.",
    "Old loot, new owner — the board notices."
  ],
  tech: [
    "The smiths have been busy in the night.",
    "New tricks for the same old war.",
    "Research pays off, one grudging innovation at a time."
  ],
  barbarianReveal: [
    "Smoke on the ridge: barbarians, and they have seen you.",
    "The camp stops being a rumour.",
    "War paint, bad tempers, and a very old grudge."
  ]
};
var flavorTurn = {};
function flavorLine(kind, side) {
  var list = (typeof FLAVOR !== "undefined" && FLAVOR[kind]) || null;
  if (!list || !list.length) return "";
  var i = flavorTurn[kind] || 0;
  flavorTurn[kind] = (i + 1) % list.length;
  var who = SIDE_NAME[side || (S ? S.turn : "nord")] || "";
  var text = list[i].replace(/\\{side\\}/g, who);
  logLine("flavor", text);
  return text;
}

function treasureGlyph(t) {"""
apply(OLD_TREASUREFN, NEW_DICE, "dice+flavor")

# ------------------------------------------------------- flavour hooks -----
apply("""  logLine("tech", SIDE_NAME[side] + " researches " + TECHS[tech].name + " (−" + cost + " gold) — " + TECHS[tech].blurb + ".");
  return true;""",
      """  logLine("tech", SIDE_NAME[side] + " researches " + TECHS[tech].name + " (−" + cost + " gold) — " + TECHS[tech].blurb + ".");
  flavorLine("tech", side);
  return true;""", "tech flavor")

apply("""    logLine("treasure", SIDE_NAME[side] + " claims the " + tr.bonus + " relic at " + id + " — +2 to " +
      (tr.bonus === "attack" ? "assaults launched from " + id : "the defense of " + id) + " while they hold the tile.");
  }
}""",
      """    logLine("treasure", SIDE_NAME[side] + " claims the " + tr.bonus + " relic at " + id + " — +2 to " +
      (tr.bonus === "attack" ? "assaults launched from " + id : "the defense of " + id) + " while they hold the tile.");
  }
  flavorLine("treasure", side);
}""", "treasure flavor")

apply("""    logLine("battle", SIDE_NAME[a.side] + " takes " + label(a.to) + " with " + adv + (adv === 1 ? " army" : " armies") + "!");
    claimTreasure(a.side, a.to);""",
      """    logLine("battle", SIDE_NAME[a.side] + " takes " + label(a.to) + " with " + adv + (adv === 1 ? " army" : " armies") + "!");
    flavorLine("combatWin", a.side);
    claimTreasure(a.side, a.to);""", "combat win flavor")

apply("""  a.parts.forEach(function (p) {
    if (p.left > 0) { S.tiles[p.id].immobile += p.left; p.left = 0; }
    var t = S.tiles[p.id];
    if (t.immobile > t.armies) t.immobile = t.armies;
    emptyTileOwnership(t);
  });
}""",
      """  a.parts.forEach(function (p) {
    if (p.left > 0) { S.tiles[p.id].immobile += p.left; p.left = 0; }
    var t = S.tiles[p.id];
    if (t.immobile > t.armies) t.immobile = t.armies;
    emptyTileOwnership(t);
  });
  flavorLine("combatHold", a.side);
}""", "combat hold flavor")

apply("""  revealFor(S.turn);
  ui.sel = null; ui.pendingAttack = null;
}""",
      """  revealFor(S.turn);
  flavorLine("turn", S.turn);
  ui.sel = null; ui.pendingAttack = null;
}""", "turn flavor")

# Barbarian reveals: note a stack the human side can now see, once per tile.
apply("""  S.fog[side] = Object.keys(S.tiles).filter(function (id) { return seen[id]; }).sort();
}""",
      """  var before = {};
  S.fog[side].forEach(function (id) { before[id] = 1; });
  S.fog[side] = Object.keys(S.tiles).filter(function (id) { return seen[id]; }).sort();
  // 0299 flavour: a barbarian stack that just came into view is an event once,
  // not a rule. Flavour only — nothing about the reveal itself changes here.
  if (side === humanSide()) {
    S.barbSeen = S.barbSeen || {};
    S.fog[side].forEach(function (id) {
      var t = S.tiles[id];
      if (!t || t.barbarians <= 0 || before[id] || S.barbSeen[id]) return;
      S.barbSeen[id] = 1;
      flavorLine("barbarianReveal", side);
    });
  }
}""", "barbarian reveal flavor")

# --------------------------------------------------------- plains class ----
apply("""      var cls = "tile";
      if (t.terrain === "hills") cls += " hills";""",
      """      var cls = "tile";
      // 0299: name plains explicitly so its illustrated texture has a hook.
      if (t.terrain === "plains") cls += " plains";
      if (t.terrain === "hills") cls += " hills";""", "plains class")

# ------------------------------------------------------------- dice in log --
apply("""    " — round " + a.round + ": " + atkArmies + " + 🎲" + aRoll + (atkBonus ? " + 2 relic" : "") + (atkTech ? " + 1 tech" : "") + " = " + atkTotal + " vs " + defArmies + " + 🎲" + dRoll +""",
      """    " — round " + a.round + ": " + atkArmies + " + " + dieFace(aRoll) + (atkBonus ? " + 2 relic" : "") + (atkTech ? " + 1 tech" : "") + " = " + atkTotal + " vs " + defArmies + " + " + dieFace(dRoll) +""",
      "dice in assault")

# ----------------------------------------------------------- barb badge -----
apply("""      var barb = t.barbarians > 0
        ? '<span class="barb' + (t.camp ? " camp" : "") + '" title="barbarians: they attack after your turn">b' + t.barbarians + (t.camp ? " camp" : "") + "</span>" : "";""",
      """      var barb = t.barbarians > 0
        ? '<span class="barb' + (t.camp ? " camp" : "") + '" title="barbarians: they attack after your turn">' +
          BARB_ICON + '<span class="blwrap">b' + t.barbarians + (t.camp ? '<span class="bl"> camp</span>' : "") + "</span></span>" : "";""", "barb badge")

# ------------------------------------------------------------- renderLog ---
apply("""function renderLog() {
  var html = "";
  S.log.forEach(function (e) {
    html += '<div class="' + (e.kind === "battle" || e.kind === "win" ? "battle" : "") + '">' +
      '<span class="lt">' + SIDE_NAME[e.side] + " · turn " + Math.ceil(e.ply / 2) + "</span>" + e.text + "</div>";
  });
  $("log").innerHTML = html || "<div>No moves yet.</div>";
}""",
      """function renderLog() {
  var html = "";
  S.log.forEach(function (e) {
    var cls = e.kind === "battle" || e.kind === "win" ? "battle" :
      e.kind === "flavor" ? "flavor" :
      e.kind === "comment" ? "comment" : "";
    // Flavour and bridge comments are asides: no turn stamp, and the comment
    // already names its author, so it is not attributed to a side.
    if (e.kind === "flavor") { html += '<div class="flavor" data-kind="flavor">' + e.text + "</div>"; return; }
    if (e.kind === "comment") { html += '<div class="comment" data-kind="comment"><span class="lt">Juno</span>' + e.text + "</div>"; return; }
    html += '<div class="' + cls + '" data-kind="' + e.kind + '">' +
      '<span class="lt">' + SIDE_NAME[e.side] + " · turn " + Math.ceil(e.ply / 2) + "</span>" + e.text + "</div>";
  });
  $("log").innerHTML = html || "<div>No moves yet.</div>";
}""", "renderLog")

# ---------------------------------------------------- bridge move comments --
apply("""function tryApplyJunoReply(data) {
  if (!data || typeof data !== "object") return false;
  var st = data.state || data;
  if (!st || typeof st !== "object") return false;
  if (!(st.turn === "nord" || (st.state && st.state.turn === "nord"))) return false;
  if (st.state && st.state.tiles) { adoptState(st.state); return true; }
  if (data.builds || data.moves) { applyPlan("ember", data); if (!S.winner) endPly(); return true; }
  if (st.builds || st.moves) { applyPlan("ember", st); if (!S.winner) endPly(); return true; }
  if (st.tiles) { adoptState(st); return true; }
  return false;
}""",
      """// 0299: display a move comment when the bridge's reply carries one. The
// deployed bridge (v11) returns {id, move, state} and no comment, so this
// shows nothing extra for it — and it never invents a line. Keys are checked
// defensively because the comment field is the bridge's, not the page's.
function escapeText(s) {
  return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}
function findComment(data, st) {
  var keys = ["comment", "move_comment", "moveComment", "commentary"];
  var holders = [data, data.move, st, st && st.state];
  for (var h = 0; h < holders.length; h++) {
    if (!holders[h] || typeof holders[h] !== "object") continue;
    for (var k = 0; k < keys.length; k++) {
      var v = holders[h][keys[k]];
      if (typeof v === "string" && v.trim()) {
        var text = v.trim();
        if (text.length > 400) text = text.slice(0, 400) + "…";
        return text;
      }
    }
  }
  return "";
}
function noteJunoComment(data, st) {
  var text = findComment(data, st);
  if (!text) return false;
  // adoptState/endPly may have logged above this line, so scan the recent tail
  // rather than assuming the comment is at the head.
  var recent = S.log.slice(0, 4);
  for (var i = 0; i < recent.length; i++) {
    if (recent[i].kind === "comment" && recent[i].text === escapeText(text)) return true;
  }
  logLine("comment", escapeText(text));
  return true;
}
function tryApplyJunoReply(data) {
  if (!data || typeof data !== "object") return false;
  var st = data.state || data;
  if (!st || typeof st !== "object") return false;
  if (!(st.turn === "nord" || (st.state && st.state.turn === "nord"))) return false;
  // The comment only rides on a reply the page actually applies, so the log
  // never shows a remark from an ignored or malformed payload.
  if (st.state && st.state.tiles) { adoptState(st.state); noteJunoComment(data, st); return true; }
  if (data.builds || data.moves) { applyPlan("ember", data); if (!S.winner) endPly(); noteJunoComment(data, st); return true; }
  if (st.builds || st.moves) { applyPlan("ember", st); if (!S.winner) endPly(); noteJunoComment(data, st); return true; }
  if (st.tiles) { adoptState(st); noteJunoComment(data, st); return true; }
  return false;
}""", "juno comment")

# -------------------------------------------------------- subtitle/legend --
apply("""      <h1>Pocket Conquest</h1>""",
      """      <h1>Pocket Conquest<span class="crest" aria-hidden="true">♛</span></h1>""", "title crest")

apply("""          <span><b style="color:var(--gold)">◆</b> treasure — gold, armies, or a +2 relic</span>""",
      """          <span><b style="color:#f4cf7a">◆</b> treasure — gold, armies, or a +2 relic</span>""", "legend gold")
apply("""          <span><b style="color:#8d877c">?</b> unrevealed — move a stack adjacent to flip it</span>""",
      """          <span><b style="color:#e8dcc4">?</b> unrevealed — move a stack adjacent to flip it</span>""", "legend fog")
apply("""          <span><b style="color:#b33">b2</b> barbarians — 2 armies, hidden camp until revealed</span>""",
      """          <span><b style="color:#ffd0c4">b2</b> barbarians — 2 armies, hidden camp until revealed</span>""", "legend barb")

path.write_text(src, encoding="utf-8")
print(f"applied {edits} edits to {path}")
