"""End-to-end smoke test. Run python test_edupulse.py in a clean checkout."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parent


def exercise(page, tmp):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.set_default_timeout(3500)
    page.goto((ROOT / "prototypeforstudentinovation.html").as_uri())
    page.wait_for_url("**/index.html")

    def action(key):
        page.locator(f'[data-do="{key}"]:visible').first.click()

    def nav(target):
        if page.viewport_size["width"] <= 1010:
            page.locator("#mobile [data-do=menu]").click()
        page.locator(f'nav [data-id="{target}"]').click()

    def edit(**values):
        for name, value in values.items():
            page.locator(f'dialog [name="{name}"]').fill(str(value))
        page.locator("dialog button[type=submit]").click()

    def state():
        return page.evaluate("JSON.parse(localStorage.getItem('edupulse.workspace.v1'))")

    def fresh():
        nav("settings")
        action("clear")
        page.click("#confirm")

    def download(selector, name):
        with page.expect_download() as event:
            page.locator(selector).first.click()
        path = tmp / name
        event.value.save_as(path)
        return path

    expect(page.locator(".metrics")).to_contain_text("22% of weekly goal")
    assert page.evaluate("validate(db) && bank.length===24 && notes.length===8")
    assert page.evaluate('monday("2027-01-03")==="2026-12-28"')
    assert page.evaluate('shift(1,"2028-02-28")==="2028-02-29"')
    action("quick")
    assert page.locator("[data-do=check]").is_disabled()
    for i in range(10):
        answer = page.evaluate("quiz.items[quiz.pos].ans")
        choice = answer if i else (answer + 1) % 4
        page.click(f'[data-do=choose][data-id="{choice}"]')
        action("check")
        action("next")
    assert state()["history"][0]["score"] == 9
    action("retry")
    expect(page.locator(".deck")).to_contain_text("1 of 1")
    action("quit")
    page.click("#confirm")
    print("PASS  Legacy entry, demo metrics, date math, quiz scoring and retry")

    fresh()
    assert not state()["demo"] and not state()["history"]
    action("profile")
    edit(name="Test user", course="Semester 1", goal=10)
    nav("task")
    action("task")
    edit(title="Read chapter 4", s="Statistics")
    page.reload()
    expect(page.locator(".hero")).to_contain_text("Test user")
    action("done")
    assert state()["tasks"][0]["done"]
    nav("task")
    page.locator('[data-id="Completed"]').click()
    page.click(".task .textBtn")
    edit(title="Read chapters 4 and 5")
    assert state()["tasks"][0]["title"].endswith("5")

    nav("chart")
    action("attend")
    edit(s="C", count=4, present=5)
    expect(page.locator("#formError")).to_contain_text("cannot exceed")
    edit(present=3)
    expect(page.locator(".metrics")).to_contain_text("75%")
    nav("calendar")
    action("session")
    edit(title="Study", s="C", minutes=60, time="14:00")
    action("fromSlot")
    edit()
    nav("chart")
    expect(page.locator(".metrics")).to_contain_text("10% of weekly goal")
    assert page.evaluate("validate(db)")
    print("PASS  Reset, profile, persistence, tasks, attendance, timetable and weekly log")

    nav("book")
    action("note")
    edit(title="<b>Week one</b>", s="C", body="Pointer: An address holder\nArray: Indexed elements")
    page.fill("#search", "Week one")
    expect(page.locator("#results h3")).to_have_text("<b>Week one</b>")
    path = download("article [data-do=download]", "notes.txt")
    assert "Indexed elements" in path.read_text(encoding="utf-8")
    action("read")
    page.click("dialog [data-do=revise]")
    action("flip")
    expect(page.locator(".flip")).to_contain_text("An address holder")
    action("nextCard")
    expect(page.locator(".flip")).to_contain_text("Array")
    action("nextCard")
    page.fill("#source", "Queue: FIFO")
    action("summary")
    expect(page.locator("dialog .pad")).to_contain_text("Queue: FIFO")
    page.click("dialog [data-do=close]")
    action("generate")
    action("flip")
    expect(page.locator(".flip")).to_contain_text("FIFO")
    action("nextCard")
    expect(page.locator("#source")).to_have_value("Queue: FIFO")
    action("teacher")
    action("question")
    edit(s="C", title="Value of 0! ?", opt0=1, opt1=2, opt2=3, opt3=4, why="Empty product")
    assert len(state()["questions"]) == 1
    action("makePack")
    for checkbox in page.locator("dialog input[type=checkbox]").all():
        checkbox.check()
    path = download("#savePack", "pack.json")
    pack = json.loads(path.read_text())
    assert set(pack) == {"type", "notes", "questions"}
    assert len(pack["questions"]) == len(pack["notes"]) == 1
    assert "Test user" not in path.read_text()
    action("student")
    nav("quiz")
    page.locator('button.textBtn[data-do=subjectQuiz][data-id="C"]').click()
    action("choose")
    action("check")
    action("next")
    assert state()["history"][0]["score"] == 1
    print("PASS  Notes, literal text, downloads, revision cards, teacher questions and study packs")

    nav("settings")
    backup = download("main [data-do=export]", "backup.json")
    snapshot = state()
    fresh()
    nav("book")
    page.set_input_files("#packFile", path)
    page.click("#addPack")
    assert len(state()["notes"]) == 1 and not state()["tasks"]
    page.set_input_files("#packFile", path)
    expect(page.locator("#notice")).to_contain_text("No new study materials")
    nav("settings")
    invalid = tmp / "invalid.json"
    bad = json.loads(backup.read_text())
    bad["tasks"][0]["due"] = "2026-02-30"
    invalid.write_text(json.dumps(bad))
    page.set_input_files("#importFile", invalid)
    expect(page.locator("#notice")).to_contain_text("Invalid backup")
    assert not state()["tasks"]
    page.set_input_files("#importFile", backup)
    page.click("#confirm")
    assert state() == snapshot
    nav("task")
    page.locator('[data-id="Completed"]').click()
    page.click(".task .textBtn")
    action("remove")
    page.click("#confirm")
    assert not state()["tasks"]
    print("PASS  Study pack merge, duplicate handling, invalid backup, restore and deletion")

    action("theme")
    page.reload()
    expect(page.locator("html")).to_have_class("dark")
    for width in [320, 390, 768, 1024, 1440]:
        page.set_viewport_size({"width": width, "height": 800})
        for section in ["home", "task", "calendar", "card", "chart", "book", "quiz", "settings"]:
            nav(section)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), (width, section)
    assert not errors, errors
    print("PASS  Theme persistence and navigation at five viewport widths")


if __name__ == "__main__":
    with sync_playwright() as pw, TemporaryDirectory() as directory:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        try:
            exercise(browser.new_page(), Path(directory))
        finally:
            browser.close()

