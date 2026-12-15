"""End-to-end and layout QA for the interactive companion (Playwright, Chromium).

    py -m pip install playwright && py -m playwright install chromium   (one time)
    py qa/run_qa.py                 # unit tests + full family journey + layout sweep
    py qa/run_qa.py --quick         # skip the big layout sweep

Serves the repository on a free port, so the app runs exactly as it does from /app/.
Screenshots go to qa/out/ (gitignored). Needs the access code in _etsy_delivery/ACCESS_CODE.txt
or the ADVENTURE_CODE environment variable.
"""
import json
import os
import re
import socket
import sys
import threading
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "qa" / "out"
OUT.mkdir(parents=True, exist_ok=True)


def access_code():
    if os.environ.get("ADVENTURE_CODE"):
        return os.environ["ADVENTURE_CODE"]
    txt = (ROOT / "_etsy_delivery" / "ACCESS_CODE.txt").read_text(encoding="utf-8")
    return re.search(r"code:\s*(\S+)", txt).group(1)


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    httpd = ThreadingHTTPServer(("127.0.0.1", port), partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, f"http://127.0.0.1:{port}"


FAILS = []
def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


def new_page(browser, w, h, mobile):
    ctx = browser.new_context(viewport={"width": w, "height": h}, is_mobile=mobile, has_touch=mobile,
                              device_scale_factor=2 if mobile else 1, accept_downloads=True, service_workers="block")
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and "404" not in m.text and errors.append(m.text))
    return ctx, page, errors


def unlock_and_onboard(page, base, members=("Ellie", "Sam")):
    page.goto(base + "/app/")
    page.fill("#code", access_code())
    page.click(".gate-form button[type=submit]")
    page.wait_for_selector(".onboarding")
    page.click('[data-nav="1"]')
    page.fill("#ob-name", "The Tester Family")
    page.click('[data-nav="1"]')
    for m in members:
        page.fill('#ob-add input[name="name"]', m)
        page.click("#ob-add button[type=submit]")
    page.click('[data-nav="1"]')
    page.click('[data-nav="1"]')
    page.wait_for_selector(".topbar", timeout=8000)
    page.wait_for_timeout(400)


def dismiss_dialogs(page):
    for _ in range(6):
        if not page.locator(".dlg").count():
            return
        btn = page.locator(".dlg [data-ok], .dlg [data-close], .dlg [data-x]").first
        if btn.count():
            btn.click()
        else:
            page.keyboard.press("Escape")
        page.wait_for_timeout(350)


def journey_test(browser, base):
    print("\n== Family journey (phone 390x844) ==")
    ctx, page, errors = new_page(browser, 390, 844, True)
    page.goto(base + "/app/")
    page.fill("#code", "WRONG-CODE")
    page.click(".gate-form button[type=submit]")
    page.wait_for_timeout(300)
    check("doesn't match" in page.inner_text("#code-err"), "wrong access code shows a friendly error")
    unlock_and_onboard(page, base)
    check(page.inner_text("#brand-family") == "The Tester Family", "family name shown in header")
    check("Light Breaks In" in page.inner_text(".quest-title"), "home shows Day 1 from canonical data")
    page.click(".cta")
    page.wait_for_selector(".step-panel")
    check("Genesis 1:1-5" in page.inner_text(".scripture-big"), "Read step shows the Scripture reference")
    plan = json.loads((ROOT / "data" / "year-plan.json").read_text(encoding="utf-8"))
    expected = {1: plan[0]["discover"], 2: plan[0]["familyPrompt"], 3: plan[0]["do"], 4: plan[0]["pray"]}
    for step in range(1, 6):
        page.click('[data-move="1"]')
        page.wait_for_timeout(450)
        if step in expected:
            check(expected[step] in page.inner_text(".step-panel"), f"step {step} matches canonical text")
        if step == 2:
            page.click("[data-spin]")
            page.wait_for_timeout(3500)
            check("answers first" in page.inner_text("#spinner"), "Who-answers-first spinner picks someone")
            page.fill("#day-note", "We loved the lamp activity")
            page.wait_for_timeout(800)
    check(page.locator("[data-complete]").count() == 1, "completion seal appears on the last step")
    page.click("[data-complete]")
    page.wait_for_selector(".day-reveal", timeout=5000)
    check("Adventure complete" in page.inner_text(".dlg"), "completion celebration shows")
    page.screenshot(path=str(OUT / "journey-celebrate.png"))
    page.click(".dlg [data-close]")
    page.wait_for_selector(".badge-reveal", timeout=4000)
    check("First Step" in page.inner_text(".badge-reveal"), "First Step badge is awarded")
    dismiss_dialogs(page)
    check(page.inner_text("#star-pill b") == "1", "header star count = 1")
    check(page.inner_text("#streak-pill b") == "1", "streak = 1")

    # revisit is idempotent
    page.evaluate("location.hash = '#/day/1'"); page.wait_for_selector(".step-panel")
    page.click('.rail-step[data-step="5"]'); page.wait_for_timeout(300)
    page.click("[data-complete]"); page.wait_for_timeout(1500); dismiss_dialogs(page)
    check(page.inner_text("#star-pill b") == "1", "re-completing a day never adds a second star")

    # weekly quiz -> Scripture card
    page.evaluate("location.hash = '#/quiz/1'"); page.wait_for_selector("[data-start]")
    page.click("[data-start]")
    for i in range(5):
        page.wait_for_selector(".q-opt")
        check("turn" in page.inner_text(".quiz-top"), f"quiz question {i + 1} shows whose turn it is") if i == 0 else None
        page.locator(".q-opt").first.click()
        page.wait_for_selector(".fb")
        page.click("[data-next]")
    page.wait_for_selector(".score-orb")
    check(page.locator(".card-reveal .scard").count() == 1, "finishing the quiz reveals the Week 1 Scripture card")
    page.wait_for_selector(".badge-reveal", timeout=5000)
    check("Quiz Explorer" in page.inner_text(".badge-reveal"), "Quiz Explorer badge is awarded")
    dismiss_dialogs(page)
    page.click("[data-card]"); page.wait_for_selector(".card-img", timeout=8000)
    check("In the beginning God created" in (page.get_attribute(".card-img", "alt") or ""), "card preview has the verse as alt text")
    with page.expect_download() as dl:
        page.click('[data-save="card"]')
    cpath = OUT / "card-week-01.png"; dl.value.save_as(cpath)
    check(cpath.stat().st_size > 50_000 and cpath.read_bytes()[:4] == b"\x89PNG", "Scripture card downloads as a PNG")
    with page.expect_download() as dl:
        page.click('[data-save="bookmark"]')
    dl.value.save_as(OUT / "bookmark-week-01.png")
    page.screenshot(path=str(OUT / "card-dialog.png"))
    dismiss_dialogs(page)
    page.evaluate("location.hash = '#/cards'"); page.wait_for_selector(".card-grid")
    check(page.locator('a.card-slot[data-w="1"]').count() == 1, "Week 1 card is in the collection")
    for wk in (40, 52):
        page.evaluate(f"location.hash = '#/quiz/{wk}'"); page.wait_for_selector(f".quiz-stage, .quiz-soon")
        page.wait_for_timeout(150)
        check(page.locator(".quiz-soon").count() == 0 and page.locator("[data-start]").count() == 1, f"Week {wk} quiz is ready to play")

    # huddle + story order game
    page.evaluate("location.hash = '#/week/1'"); page.wait_for_selector("#order-game")
    titles = [d["title"] for d in plan[:7]]
    for t in titles:
        page.locator(".order-item", has_text=t).first.click()
        page.wait_for_timeout(120)
    check("Perfect" in page.inner_text(".order-status"), "Story Order Challenge can be solved")
    page.locator("textarea[data-h=learned]").fill("God is a creator")
    page.click("[data-finish]"); page.wait_for_timeout(1200)
    check(page.locator(".badge-reveal").count() == 1 and "Huddle Hero" in page.inner_text(".badge-reveal"), "Huddle Hero badge")
    dismiss_dialogs(page)

    # SOAP journal
    page.evaluate("location.hash = '#/journal'"); page.wait_for_selector("[data-new]")
    page.click("[data-new]"); page.wait_for_selector("#soap")
    page.fill('#soap textarea[name="observation"]', "God speaks and light appears.")
    page.wait_for_timeout(900)
    page.click("#soap [data-x] >> nth=-1"); page.wait_for_timeout(900)
    dismiss_dialogs(page)
    check(page.locator(".entry").count() == 1, "SOAP entry saved and listed")
    page.fill("#j-q", "nothing-matches-this"); page.wait_for_timeout(200)
    check(page.locator(".entry").count() == 0, "journal search filters")
    page.fill("#j-q", "light"); page.wait_for_timeout(200)
    check(page.locator(".entry").count() == 1, "journal search finds the entry")

    # prayers
    page.evaluate("location.hash = '#/prayers'"); page.wait_for_selector("#add-prayer")
    page.fill('#add-prayer input[name="title"]', "Grandma's surgery")
    page.click("#add-prayer button[type=submit]"); page.wait_for_timeout(700); dismiss_dialogs(page)
    check(page.locator(".prayer").count() == 1, "prayer added")
    page.click('[data-act="answer"]'); page.wait_for_selector("#ans")
    page.fill('#ans textarea[name="praise"]', "She is recovering well")
    page.click("#ans button[type=submit]"); page.wait_for_timeout(1500); dismiss_dialogs(page)
    page.click('[data-f="answered"]'); page.wait_for_timeout(300)
    check("recovering" in page.inner_text("#p-list"), "answered prayer with praise note")

    # persistence across reload
    page.wait_for_timeout(500)
    page.reload(); page.wait_for_selector(".topbar")
    check(page.inner_text("#star-pill b") == "1", "progress survives a reload")

    # backup -> erase -> restore
    page.evaluate("location.hash = '#/settings'"); page.wait_for_selector("[data-backup]")
    with page.expect_download() as dl:
        page.click("[data-backup]")
    path = OUT / "backup.json"; dl.value.save_as(path)
    backup = json.loads(path.read_text(encoding="utf-8"))
    check(backup["format"] == "family-bible-adventure-365-backup" and "1" in backup["data"]["progress"]["completions"], "backup file has progress")
    check(access_code() not in path.read_text(encoding="utf-8"), "backup never contains the access code")
    # full-year backup to test the finale
    full = json.loads(json.dumps(backup))
    for d in range(1, 366):
        full["data"]["progress"]["completions"].setdefault(str(d), {"date": "2027-01-01", "at": "2027-01-01T12:00:00Z", "members": []})
    (OUT / "backup-full.json").write_text(json.dumps(full), encoding="utf-8")
    page.set_input_files("#restore", str(OUT / "backup-full.json"))
    page.wait_for_selector(".cmp")
    check("365" in page.inner_text(".cmp"), "restore preview shows the backup summary")
    page.click('[data-c="merge"]'); page.wait_for_timeout(1200)
    check(page.inner_text("#star-pill b") == "365", "merge restore brings in all 365 days")
    page.evaluate("location.hash = '#/certificate'"); page.wait_for_selector(".certificate")
    check(page.locator(".cert-lock").count() == 0 and page.locator("[data-print]").count() == 1, "Day 365 unlocks the certificate")
    page.fill('#cert-form input[name="name"]', "The Carter Family"); page.wait_for_timeout(200)
    check(page.inner_text("#c-name") == "The Carter Family", "certificate names are editable")
    page.screenshot(path=str(OUT / "certificate.png"))
    page.evaluate("location.hash = '#/week/53'"); page.wait_for_selector(".year-stats")
    check("365" in page.inner_text(".year-stats"), "year-end celebration shows the year in numbers")

    # reset keeps journals
    page.evaluate("location.hash = '#/settings'"); page.wait_for_selector("[data-reset]")
    page.click("[data-reset]"); page.wait_for_selector(".dlg [data-v='1']"); page.click(".dlg [data-v='1']")
    page.wait_for_timeout(1000)
    check(page.inner_text("#star-pill b") == "0", "reset clears progress")
    page.evaluate("location.hash = '#/journal'"); page.wait_for_timeout(500)
    check(page.locator(".entry").count() == 1, "reset keeps the journal")
    check(not errors, "no JavaScript errors during the journey" + (f": {errors[:3]}" if errors else ""))
    ctx.close()


SIZES = [("phone-se", 360, 640, True), ("phone", 390, 844, True), ("phone-land", 844, 390, True), ("tablet", 768, 1024, True),
         ("tablet-land", 1024, 768, True), ("laptop", 1280, 800, False), ("desktop", 1920, 1080, False)]
ROUTES = ["#/", "#/journey", "#/quiz/1", "#/cards", "#/day/1", "#/day/1@2", "#/day/1@5", "#/week/1", "#/journal", "#/prayers", "#/badges", "#/certificate", "#/settings", "#/family", "#/week/53"]


def layout_sweep(browser, base):
    print("\n== Layout sweep ==")
    for name, w, h, mobile in SIZES:
        ctx, page, errors = new_page(browser, w, h, mobile)
        page.goto(base + "/app/"); page.wait_for_selector("#code")
        page.screenshot(path=str(OUT / f"{name}-00-gate.png"))
        unlock_and_onboard(page, base)
        problems = []
        for i, r in enumerate(ROUTES, 1):
            route, _, step = r.partition("@")
            page.evaluate(f"location.hash = '{route}'"); page.wait_for_timeout(700)
            if step:
                page.click(f'.rail-step[data-step="{step}"]'); page.wait_for_timeout(500)
            over = page.evaluate("document.documentElement.scrollWidth - innerWidth")
            if over > 1:
                problems.append(f"{r}: horizontal overflow {over}px")
            small = page.evaluate("""() => [...document.querySelectorAll('#view button, #view a.btn, #view input, #view select, .tabbar a, .topbar a, .topbar button')]
              .filter(e => e.offsetParent && !e.closest('.visually-hidden') && getComputedStyle(e).visibility !== 'hidden' && e.type !== 'radio' && e.type !== 'checkbox' && e.type !== 'file')
              .map(e => [e, e.getBoundingClientRect()]).filter(([e, b]) => b.width > 0 && (b.width < 43.5 || b.height < 43.5))
              .map(([e, b]) => (e.textContent.trim() || e.getAttribute('aria-label') || e.name || e.tagName).slice(0, 30) + ' ' + Math.round(b.width) + 'x' + Math.round(b.height))""")
            if small:
                problems.append(f"{r}: small tap targets {small[:4]}")
            offscreen = page.evaluate("""() => [...document.querySelectorAll('#view .btn, .tabbar a')].filter(e => e.offsetParent)
              .map(e => e.getBoundingClientRect()).filter(b => b.right > innerWidth + 1 || b.left < -1).length""")
            if offscreen:
                problems.append(f"{r}: {offscreen} buttons off-screen sideways")
            page.screenshot(path=str(OUT / f"{name}-{i:02d}-{route.strip('#/').replace('/', '-') or 'home'}{'-s' + step if step else ''}.png"))
        check(not problems, f"{name} {w}x{h}: layout" + (": " + "; ".join(problems[:6]) if problems else ""))
        check(not errors, f"{name}: no JS errors" + (f": {errors[:2]}" if errors else ""))
        ctx.close()


def unit_tests(browser, base):
    print("\n== Unit tests ==")
    ctx, page, errors = new_page(browser, 1000, 800, False)
    page.goto(base + "/tests/unit.html")
    page.wait_for_function("window.__results", timeout=20000)
    r = page.evaluate("window.__results")
    check(r["pass"] == r["total"], f"unit tests {r['pass']}/{r['total']}" + (f" {r['failures']}" if r["failures"] else ""))
    ctx.close()


def main():
    httpd, base = serve()
    t0 = time.time()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        unit_tests(browser, base)
        journey_test(browser, base)
        if "--quick" not in sys.argv:
            layout_sweep(browser, base)
        browser.close()
    httpd.shutdown()
    print(f"\n{'PASSED' if not FAILS else 'FAILED'}: {len(FAILS)} problem(s) in {time.time() - t0:.0f}s. Screenshots: {OUT}")
    for f in FAILS:
        print("  -", f)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
