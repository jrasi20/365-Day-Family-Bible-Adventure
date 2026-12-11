"""Full-page screenshots of the dashboard, quiz and cards with realistic progress (for visual review).

    py qa/showcase.py      -> qa/out/show-*.png
"""
import json
from playwright.sync_api import sync_playwright
from run_qa import serve, new_page, unlock_and_onboard, dismiss_dialogs, OUT, ROOT

DONE_DAYS = range(1, 41)          # Weeks 1-5 complete, Week 6 underway
QUIZ_WEEKS = [1, 2, 3, 4]


def seed(page):
    page.evaluate("location.hash = '#/settings'"); page.wait_for_selector("[data-backup]")
    with page.expect_download() as dl:
        page.click("[data-backup]")
    path = OUT / "show-base.json"; dl.value.save_as(path)
    b = json.loads(path.read_text(encoding="utf-8"))
    for d in DONE_DAYS:
        b["data"]["progress"]["completions"][str(d)] = {"date": f"2027-01-{min(d, 28):02d}", "at": "2027-01-01T12:00:00Z", "members": []}
    b["data"]["progress"]["currentDay"] = max(DONE_DAYS) + 1
    for w in QUIZ_WEEKS:
        b["data"]["huddles"][str(w)] = {"completedAt": "2027-01-07T12:00:00Z", "quiz": {"completedAt": "2027-01-07T12:00:00Z", "best": 4, "last": 4, "plays": 1}}
    path.write_text(json.dumps(b), encoding="utf-8")
    page.set_input_files("#restore", str(path)); page.wait_for_selector(".cmp")
    page.click('[data-c="merge"]')
    page.wait_for_timeout(1200); dismiss_dialogs(page)


def main():
    httpd, base = serve()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, w, h, mobile in [("phone", 390, 844, True), ("laptop", 1280, 800, False)]:
            ctx, page, errors = new_page(browser, w, h, mobile)
            unlock_and_onboard(page, base)
            seed(page)
            for route, tag in [("#/", "home"), ("#/week/6", "huddle"), ("#/quiz/6", "quiz-intro"), ("#/cards", "cards")]:
                page.evaluate(f"location.hash = '{route}'"); page.wait_for_timeout(1600); dismiss_dialogs(page)
                page.screenshot(path=str(OUT / f"show-{name}-{tag}.png"), full_page=True)
            page.evaluate("location.hash = '#/quiz/6'"); page.wait_for_selector("[data-start]"); page.click("[data-start]")
            page.wait_for_selector(".q-opt"); page.screenshot(path=str(OUT / f"show-{name}-quiz-q.png"))
            page.locator(".q-opt").nth(1).click(); page.wait_for_selector(".fb"); page.wait_for_timeout(400)
            page.screenshot(path=str(OUT / f"show-{name}-quiz-fb.png"))
            for _ in range(5):
                if page.locator("[data-next]").count():
                    page.click("[data-next]"); page.wait_for_timeout(200)
                if page.locator(".q-opt:not([disabled])").count():
                    page.locator(".q-opt").first.click(); page.wait_for_selector(".fb")
            if page.locator("[data-next]").count():
                page.click("[data-next]")
            page.wait_for_selector(".score-orb"); page.wait_for_timeout(1800)
            page.screenshot(path=str(OUT / f"show-{name}-quiz-end.png"))
            print(name, "errors:", errors[:3])
            ctx.close()
        browser.close()
    httpd.shutdown()


if __name__ == "__main__":
    main()
