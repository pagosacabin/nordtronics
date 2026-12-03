"""0350 screenshots at 412px: the four tiers, the mode cards, the Agent pane closed/open,
and the intro tagline. Also measures the Quick Start size and whether the menu still fits."""
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8994/index.html"
OUT = sys.argv[2] if len(sys.argv) > 2 else "."

def shot(page, name):
    page.screenshot(path=f"{OUT}/{name}.png", full_page=False)
    print("shot", name)

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 412, "height": 915}, device_scale_factor=2)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))

    # intro / menu with tagline
    page.goto(BASE + "#/intro")
    page.wait_for_timeout(700)
    tag = page.locator(".menu-tagline")
    print("tagline text:", tag.inner_text())
    box = tag.bounding_box()
    nav = page.locator(".splash-menu").bounding_box()
    btn = page.locator("#introDocsBtn").bounding_box()
    print("tagline box:", box, "menu box:", nav, "last button bottom:", btn["y"] + btn["height"])
    print("doc scrollHeight/innerHeight:", page.evaluate("[document.documentElement.scrollHeight, window.innerHeight]"))
    shot(page, "0350-intro-412")

    # docs: quick start (default open tier)
    page.goto(BASE + "#/docs")
    page.wait_for_timeout(500)
    qs = page.locator("#tier-quickstart")
    print("quickstart open:", qs.evaluate("el => el.open"))
    print("tier order:", page.evaluate("Array.from(document.querySelectorAll('.docs .tier')).map(e=>e.id)"))
    txt = qs.inner_text()
    words = len(txt.split())
    lines = [l for l in txt.splitlines() if l.strip()]
    print("quickstart words:", words, "non-empty lines:", len(lines))
    shot(page, "0350-docs-quickstart-412")

    for tier in ["tier-basic", "tier-advanced", "tier-complete"]:
        page.evaluate("""(id) => {
            document.querySelectorAll('.docs .tier').forEach(e => { e.open = (e.id === id); });
        }""", tier)
        page.wait_for_timeout(250)
        page.locator("#" + tier).scroll_into_view_if_needed()
        shot(page, f"0350-docs-{tier.replace('tier-','')}-412")

    # complete tier must contain the pre-existing text verbatim
    keep = page.evaluate("""() => {
      const t = document.querySelector('#tier-complete');
      const p = Array.from(t.querySelectorAll('p')).find(x => x.textContent.startsWith('A 7'));
      return p ? p.textContent : null;
    }""")
    print("complete tier first para:", (keep or "")[:90])

    # mode cards
    page.goto(BASE + "#/play")
    page.wait_for_timeout(500)
    order = page.evaluate("Array.from(document.querySelectorAll('.opp-card')).map(c=>[c.getAttribute('data-mode'), c.querySelector('span').textContent, Math.round(c.getBoundingClientRect().height)])")
    print("card order/desc/height:", order)
    shot(page, "0350-play-cards-412")

    # agent pane: closed by default
    page.evaluate("""() => { const sel = document.querySelector('#modeSel'); sel.value = 'agent'; sel.dispatchEvent(new Event('change')); }""")
    page.wait_for_timeout(500)
    vis = page.locator("#mode-agent").is_visible()
    det = page.locator("#mode-agent details")
    print("agent pane visible:", vis, "details open:", det.evaluate("el => el.open"))
    shot(page, "0350-agent-closed-412")
    page.locator("#mode-agent details summary").click()
    page.wait_for_timeout(250)
    print("details open after tap:", det.evaluate("el => el.open"))
    shot(page, "0350-agent-open-412")

    print("page errors:", errors)
    b.close()
