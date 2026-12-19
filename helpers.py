import logging
import re
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from config import ROOT, WAIT_SECONDS
from locators import L, VALID_CLASSES, INVALID_CLASSES

LOG_DIR = ROOT / "logs"
SHOT_DIR = ROOT / "screenshots"
REPORT_DIR = ROOT / "reports"
for directory in (LOG_DIR, SHOT_DIR, REPORT_DIR):
    directory.mkdir(exist_ok=True)

logger = logging.getLogger("qloapps.pim")
logger.setLevel(logging.INFO)
if not logger.handlers:
    handler = logging.FileHandler(LOG_DIR / "automation.log", encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)

def wait_visible(driver, locator, timeout=WAIT_SECONDS):
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))

def wait_present(driver, locator, timeout=WAIT_SECONDS):
    return WebDriverWait(driver, timeout).until(EC.presence_of_element_located(locator))

def wait_clickable(driver, locator, timeout=WAIT_SECONDS):
    return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))

def click(driver, locator):
    wait_clickable(driver, locator).click()

def enter_text(driver, locator, value, clear=True, blur=False):
    element = wait_visible(driver, locator)
    if clear:
        element.clear()
    if str(value):
        element.send_keys(str(value))
    if blur:
        element.send_keys(Keys.TAB)  # trigger front-end field validation
    return element

def visible(driver, locator):
    for element in driver.find_elements(*locator):
        try:
            if element.is_displayed():
                return True
        except StaleElementReferenceException:
            continue
    return False

def get_value(driver, field):
    # Uniform-style dropdowns can hide the native select with opacity.
    if field in ("dob_day", "dob_month", "dob_year"):
        element = wait_present(driver, L[field])
    else:
        element = wait_visible(driver, L[field])
    return element.get_attribute("value") or ""

def validation_messages(driver):
    """Return actual visible errors; an empty list means none observed yet."""
    try:
        # Prefer the individual messages, rather than the generic error count.
        messages = [
            element.text.strip()
            for element in driver.find_elements(*L["error_details"])
            if element.is_displayed() and element.text.strip()
        ]
        if messages:
            return messages

        # Some validation errors have alert text without list items.
        messages = [
            element.text.strip()
            for element in driver.find_elements(*L["profile_error"])
            if element.is_displayed() and element.text.strip()
        ]
        if messages:
            return messages

        # Preserve native browser validation support for forms that do not submit.
        messages = []
        for element in driver.find_elements(By.CSS_SELECTOR, "input:invalid, select:invalid"):
            if element.is_displayed():
                message = element.get_property("validationMessage")
                if message:
                    messages.append(message)
        return messages
    except StaleElementReferenceException:
        # A submission can replace the document between locating and reading.
        return []


def wait_validation_messages(driver, timeout=WAIT_SECONDS):
    return WebDriverWait(driver, timeout).until(validation_messages)


def take_screenshot(driver, name):
    safe = re.sub(r"[^a-zA-Z0-9_.-]+", "_", name)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    path = SHOT_DIR / f"{safe}_{stamp}.png"
    try:
        if driver.save_screenshot(str(path)):
            log_step(f"Screenshot: {path.name}")
            return path
    except Exception:
        logger.exception("Could not save screenshot")
    return None

def log_step(message):
    logger.info(message)

def field_state(driver, field):
    """Observe the actual field or its form-group's validation class."""
    element = wait_visible(driver, L[field])
    nodes = [element] + element.find_elements(
        By.XPATH,
        "./ancestor::*[contains(concat(' ',normalize-space(@class),' '),' form-group ')][1]"
    )
    classes = set()
    for node in nodes:
        classes.update((node.get_attribute("class") or "").split())
    if classes & INVALID_CLASSES:
        return "red"
    if classes & VALID_CLASSES:
        return "green"
    return "unmarked"

def expect_field_state(driver, field, expected):
    # Return False on timeout so caller can produce a specific actual/expected result.
    from selenium.common.exceptions import TimeoutException
    try:
        WebDriverWait(driver, WAIT_SECONDS).until(
            lambda d: field_state(d, field) == expected
        )
    except TimeoutException:
        pass
    actual = field_state(driver, field)
    log_step(f"Field={field}; expected={expected}; actual={actual}")
    assert actual == expected, f"{field}: expected {expected}, actual {actual}"
