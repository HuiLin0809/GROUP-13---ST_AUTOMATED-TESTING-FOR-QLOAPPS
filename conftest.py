import logging
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config import HEADLESS, WAIT_SECONDS, ROOT
from helpers import take_screenshot

@pytest.fixture
def driver(request):
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    browser = webdriver.Chrome(options=options)  # Selenium Manager manages driver
    browser.implicitly_wait(0)
    browser.set_page_load_timeout(WAIT_SECONDS * 3)

    yield browser

    # Capture a screenshot automatically if the test failed.
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        take_screenshot(browser, request.node.name + "_FAILED")
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)
