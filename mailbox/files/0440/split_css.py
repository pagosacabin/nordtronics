#!/usr/bin/env python3
"""0440 progress 3: split css/app.css into the UI stylesheet and the board
graphics stylesheet (css/graphics.css).

A rule belongs to the graphics layer when every comma-separated selector branch
targets the board/graphics surface (tile, board, fx drama, art, pieces, counters)
and is NOT scoped under #screen-game (that is the game-screen shell = UI).

Rules keep their original relative order inside each file; comments travel with
the rule that follows them. @media/@supports blocks are kept whole when all their
inner rules agree, and split into two blocks with the same prelude when mixed.
@keyframes fx-* go to graphics; every other keyframe stays in app.css.

Usage: split_css.py <page-dir>   (rewrites css/app.css, writes css/graphics.css,
                                  patches index.html's two stylesheet links)
"""
import os
import re
import sys

GFX_TOK = re.compile(
    r"(\.tile\b|\.board\b|\.board-frame|\.board-viewport|\.board-ornament|\.board-sheen"
    r"|\.colheads\b|\.ready-layer|\.rmark|\.fx\b|\.fx-|\.fogveil|\.unit-piece|\.cap-face"
    r"|\.cap-mark|\.terrain-icon|\.chest-piece|\.sigil\b|\.glyph\b|\.armies\b|\.militia\b"
    r"|\.barb\b|\.ucount|\.blwrap|\.stacked\b|\.iso-board|\.owned-(?:nord|ember|neutral)"
    r"|\.drama-on\b|#board\b)"
)


def gfx_selector(sel):
    parts = [p.strip() for p in sel.split(",") if p.strip()]
    if not parts:
        return False
    for p in parts:
        if p.startswith("#screen-game") or p.startswith("#screen-play"):
            return False
        if not GFX_TOK.search(p):
            return False
    return True


def parse_items(text, start, end):
    """Top-level items in text[start:end]: comment | stmt | rule | atblock."""
    items = []
    pos = start
    while pos < end:
        while pos < end and text[pos].isspace():
            pos += 1
        if pos >= end:
            break
        if text.startswith("/*", pos):
            cend = text.index("*/", pos) + 2
            items.append({"kind": "comment", "s": pos, "e": cend})
            pos = cend
            continue
        m = re.compile(r"[^{;]*").match(text, pos)
        sel = text[pos:m.end()]
        j = m.end()
        if j >= end:
            items.append({"kind": "tail", "s": pos, "e": end})
            break
        if text[j] == ";":
            items.append({"kind": "stmt", "s": pos, "e": j + 1, "sel": sel.strip()})
            pos = j + 1
            continue
        d = 0
        k = j
        while k < end:
            if text[k] == "{":
                d += 1
            elif text[k] == "}":
                d -= 1
                if d == 0:
                    break
            k += 1
        items.append({"kind": "rule", "s": pos, "e": k + 1, "sel": sel.strip(),
                      "open": j, "close": k})
        pos = k + 1
    return items


def classify_rule(text, sel, open_i, close_i):
    if sel.startswith("@keyframes"):
        name = sel.split()[1] if len(sel.split()) > 1 else ""
        return "gfx" if name.startswith("fx-") else "app"
    if sel.startswith("@media") or sel.startswith("@supports"):
        inner = parse_items(text, open_i + 1, close_i)
        return ("mixed", inner)
    return "gfx" if gfx_selector(sel) else "app"


def classify_inner(text, items):
    """Attach trailing comments to the next real item, then classify each."""
    groups = []
    pending = []
    for it in items:
        if it["kind"] == "comment":
            pending.append(it)
            continue
        it = dict(it)
        it["comments"] = pending
        pending = []
        groups.append(it)
    tail_comments = pending
    out = []
    for g in groups:
        if g["kind"] == "rule":
            g["cls"] = classify_rule(text, g["sel"], g["open"], g["close"])
        else:
            g["cls"] = "app"
        out.append(g)
    return out, tail_comments


def emit(text, items, keys):
    """Render the given items (each may carry attached comments) to text."""
    parts = []
    for it in items:
        for c in it.get("comments", []):
            parts.append(text[c["s"]:c["e"]])
        parts.append(text[it["s"]:it["e"]])
    return "\n".join(parts)


def main(page):
    css_path = os.path.join(page, "css", "app.css")
    gfx_path = os.path.join(page, "css", "graphics.css")
    src = open(css_path).read()
    items = parse_items(src, 0, len(src))

    app_items, gfx_items = [], []
    pending_comments = []
    for it in items:
        if it["kind"] == "comment":
            pending_comments.append(it)
            continue
        it = dict(it)
        it["comments"] = pending_comments
        pending_comments = []
        if it["kind"] in ("stmt", "tail"):
            app_items.append(it)
            continue
        cls = classify_rule(src, it["sel"], it["open"], it["close"])
        if isinstance(cls, tuple):
            inner, tail = classify_inner(src, cls[1])
            gcls = [g for g in inner if g["cls"] == "gfx"]
            acls = [g for g in inner if g["cls"] != "gfx"]
            prelude = src[it["s"]:it["open"] + 1]
            if not acls:
                gfx_items.append(it)
            elif not gcls:
                app_items.append(it)
            else:
                a_body = emit(src, acls, None)
                g_body = emit(src, gcls, None)
                app_items.append(dict(it, s=it["s"], e=it["e"],
                                      custom=prelude + "\n" + a_body + "\n}",
                                      comments=it["comments"]))
                gfx_items.append(dict(it, custom=prelude + "\n" + g_body + "\n}",
                                      comments=[]))
        elif cls == "gfx":
            gfx_items.append(it)
        else:
            app_items.append(it)

    def render(items):
        out = []
        for it in items:
            for c in it.get("comments", []):
                out.append(src[c["s"]:c["e"]])
            out.append(it.get("custom") or src[it["s"]:it["e"]])
        return "\n".join(out) + "\n"

    app_text = render(app_items)
    gfx_text = ("/* 0440 graphics layer — board, tiles, pieces, art, drama fx.\n"
                "   Split verbatim out of css/app.css (progress 3); loaded after it\n"
                "   in index.html. Interface: reads the tile DOM classes the board\n"
                "   renderer (js/03b-graphics.js) writes and the customs tokens\n"
                "   declared in app.css's :root. Replace this file to reskin the\n"
                "   board without touching panel/shell/layout rules. */\n\n"
                + render(gfx_items))
    open(css_path, "w").write(app_text)
    open(gfx_path, "w").write(gfx_text)

    idx_path = os.path.join(page, "index.html")
    idx = open(idx_path).read()
    old = '<link rel="stylesheet" href="css/app.css" />'
    new = ('<link rel="stylesheet" href="css/app.css" />\n'
           '    <link rel="stylesheet" href="css/graphics.css" />')
    if old not in idx:
        sys.exit("index.html: app.css link not found")
    if 'css/graphics.css' not in idx:
        idx = idx.replace(old, new)
        open(idx_path, "w").write(idx)
    print("app.css %d B -> %d B; graphics.css %d B; rules app=%d gfx=%d" % (
        len(src), len(app_text), len(gfx_text), len(app_items), len(gfx_items)))


if __name__ == "__main__":
    main(sys.argv[1])
