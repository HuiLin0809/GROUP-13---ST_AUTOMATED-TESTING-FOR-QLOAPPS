import csv
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config import HEADLESS, WAIT_SECONDS, ROOT, required
from helpers import take_screenshot, log_step

RESULTS = ROOT / "reports" / ("results_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".csv")

@pytest.fixture
def driver(request):
    # Check credentials BEFORE launching browser. No accidental real login.
    try:
        required("CUSTOMER_EMAIL")
        required("CUSTOMER_PASSWORD")
    except RuntimeError as exc:
        pytest.skip("BLOCKED: " + str(exc))
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    browser = webdriver.Chrome(options=options)
    request.node.browser = browser
    browser.implicitly_wait(0)
    browser.set_page_load_timeout(WAIT_SECONDS * 3)
    try:
        yield browser
    finally:
        browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    # Record a call result, or an error/skip that prevents a call.
    if report.when != "call" and not (report.when == "setup" and not report.passed):
        return
    status = "PASS" if report.passed else "BLOCKED" if report.skipped else "FAIL"
    browser = getattr(item, "browser", None)
    shot = take_screenshot(browser, item.name + "_" + status) if browser else None
    diagnostic = "Expected assertions satisfied" if report.passed else str(report.longrepr)
    with RESULTS.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(["Test", "Date", "Status", "Duration (s)", "Screenshot", "Actual result / diagnostic"])
        writer.writerow([item.name, datetime.now().isoformat(timespec="seconds"),
                         status, round(report.duration, 3), shot.name if shot else "", diagnostic])
    log_step(f"{item.name}: {status}; duration={report.duration:.3f}s")
