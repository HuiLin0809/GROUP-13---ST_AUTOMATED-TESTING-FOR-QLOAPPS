"""Group 13: TC-PIM-01 to TC-PIM-13, matching presentation slides 4–6."""
import pytest
from config import required, env, IDENTITY_URL
from locators import L
from helpers import (click, enter_text, expect_field_state, get_value,
                     wait_visible, wait_present, visible, take_screenshot, log_step,
                     wait_validation_messages)
from pages.common import login_customer
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException, ElementNotInteractableException, ElementClickInterceptedException
from selenium.webdriver.common.by import By

# ----- Part 1: Equivalence Partitioning (individual test cases) -----
# One row = one original test case. No Save or actual password change.
EP_CASES = [
    ("TC-PIM-01", "first_name", "Ali", "green"),
    ("TC-PIM-02", "first_name", "Ali123", "red"),
    ("TC-PIM-03", "last_name", "Ali", "green"),
    ("TC-PIM-04", "last_name", "Ali123", "red"),
    ("TC-PIM-05", "email", "ali@gmail.com", "green"),
    ("TC-PIM-06", "email", "ali@", "red"),
    ("TC-PIM-07", "phone", "0101234567", "green"),
    ("TC-PIM-08", "phone", "010", "red"),
    ("TC-PIM-09", "current_password", "CORRECT_PASSWORD", "green"),
    ("TC-PIM-10", "current_password", "INCORRECT_PASSWORD", "red"),
    ("TC-PIM-11", "new_password", "abc123", "green"),
    ("TC-PIM-12", "new_password", "abc", "red"),
]

@pytest.mark.parametrize("test_id, field, value, expected", EP_CASES,
                         ids=[row[0] for row in EP_CASES])
def test_field_validation(driver, test_id, field, value, expected):
    login_customer(driver)
    if value == "CORRECT_PASSWORD":
        value = required("CUSTOMER_PASSWORD")
    elif value == "INCORRECT_PASSWORD":
        value = required("CUSTOMER_PASSWORD") + "Wrong"
    enter_text(driver, L[field], value, blur=True)
    expect_field_state(driver, field, expected)

# ----- Part 2: Decision Table Testing (TC-PIM-13) -----
# R1–R5 are proposed numbering for the original blank columns.
# The user confirmed title optional, DOB fully selected or fully empty,
# and partial DOB invalid. Extra variants isolate conditions independently.
SAVE_CASES = [
    ("TC-PIM-13-R1", "valid", True),
    ("TC-PIM-13-R2-first_name", "first_name", False),
    ("TC-PIM-13-R2-last_name", "last_name", False),
    ("TC-PIM-13-R2-email", "email", False),
    ("TC-PIM-13-R2-phone", "phone", False),
    ("TC-PIM-13-R2-current_password", "current_password", False),
    ("TC-PIM-13-R3-no_title", "no_title", False),
    ("TC-PIM-13-R4-partial_dob", "partial_dob", False),
    ("TC-PIM-13-R5-short_password", "short_password", False),
    ("TC-PIM-13-EX-empty_dob", "empty_dob", True),
    ("TC-PIM-13-EX-mismatch", "mismatch", False),
]

def selected_title(driver):
    radios = driver.find_elements(*L["social_title"])
    assert radios, "Social Title radio locator not found; inspect locators.py"
    return next((radio.get_attribute("value") for radio in radios if radio.is_selected()), None)

def select_title(driver):
    if selected_title(driver) is None:
        # Use the confirmed locator for Mr. when no title is selected.
        radio = wait_present(driver, L["social_title_mr"])
        try:
            if radio.is_displayed():
                radio.click()
            else:
                click(driver, (By.CSS_SELECTOR, 'label[for="id_gender1"]'))
        except (ElementNotInteractableException, ElementClickInterceptedException):
            # QloApps styles native radio inputs; their labels are clickable.
            click(driver, (By.CSS_SELECTOR, 'label[for="id_gender1"]'))
        assert selected_title(driver) == "1", "Title selection did not take effect"

def choose_dob(driver, mode):
    values = (15, 6, 2000) if mode == "valid" else (15, None, None) if mode == "partial" else (None, None, None)
    for field, value in zip(("dob_day", "dob_month", "dob_year"), values):
        select = Select(wait_present(driver, L[field]))
        if value is None:
            # A blank, zero or dash option represents "not selected".
            blank = next((o for o in select.options
                          if (o.get_attribute("value") or "").strip() in ("", "0", "-")), None)
            assert blank is not None, f"No empty DOB option for {field}; inspect the actual dropdown"
            select.select_by_value(blank.get_attribute("value") or "")
        else:
            chosen = next((o for o in select.options
                           if (o.get_attribute("value") or "").isdigit()
                           and int(o.get_attribute("value")) == value), None)
            assert chosen is not None, f"DOB value {value} unavailable in {field}"
            select.select_by_value(chosen.get_attribute("value"))

def profile_values(driver):
    return {field: get_value(driver, field) for field in
            ("first_name", "last_name", "email", "phone", "dob_day", "dob_month", "dob_year")} | {
            "social_title": selected_title(driver)
            }

def fill_valid_profile(driver, password):
    # Keep login email unchanged. Change first name to detect persistence.
    first_name = "Ali" if get_value(driver, "first_name") != "Ali" else "Ahmad"
    for name, value in {
        "first_name": first_name, "last_name": "Ali",
        "phone": "0101234567", "current_password": password,
        "new_password": "", "confirmation": "",
    }.items():
        enter_text(driver, L[name], value, blur=True)

def reopen_profile(driver):
    driver.get(IDENTITY_URL)
    wait_visible(driver, L["first_name"])
    wait_visible(driver, L["profile_save"])

@pytest.mark.parametrize(
    "test_id, scenario, should_save",
    SAVE_CASES,
    ids=[row[0] for row in SAVE_CASES]
)
def test_save_personal_information(driver, test_id, scenario, should_save):
    password = required("CUSTOMER_PASSWORD")

    # Login using an appropriate test account
    if scenario == "no_title" and env("NO_TITLE_EMAIL") and env("NO_TITLE_PASSWORD"):
        password = env("NO_TITLE_PASSWORD")
        login_customer(driver, env("NO_TITLE_EMAIL"), password)
    else:
        login_customer(driver)

    before = profile_values(driver)

    # Social Title is mandatory
    if scenario == "no_title":
        if before["social_title"] is not None:
            pytest.skip(
                "BLOCKED: Cannot produce an empty Social Title "
                "using the current test account."
            )
    else:
        select_title(driver)

    fill_valid_profile(driver, password)

    choose_dob(
        driver,
        "partial" if scenario == "partial_dob" else
        "empty" if scenario == "empty_dob" else
        "valid"
    )

    # Change one condition only.
    # Other fields contain valid data.
    invalid_values = {
        "first_name": "Ali123",
        "last_name": "Ali123",
        "email": "ali@",
        "phone": "010",
        "current_password": password + "Wrong",
    }

    if scenario in invalid_values:
        enter_text(
            driver,
            L[scenario],
            invalid_values[scenario],
            blur=True
        )

    elif scenario == "short_password":
        enter_text(driver, L["new_password"], "abc", blur=True)
        enter_text(driver, L["confirmation"], "abc", blur=True)

    elif scenario == "mismatch":
        enter_text(driver, L["new_password"], "abc123", blur=True)
        enter_text(driver, L["confirmation"], "xyz123", blur=True)

    # Confirm Social Title is empty for the negative test
    if scenario == "no_title":
        assert selected_title(driver) is None, (
            "Social Title must be empty before executing this test."
        )

    attempted = profile_values(driver)

    # Click Save
    click(driver, L["profile_save"])

    if should_save:
        try:
            wait_visible(driver, L["profile_success"])
        except TimeoutException:
            pytest.fail(
                f"{test_id}: expected success message after Save"
            )

        take_screenshot(driver, test_id + "_SUCCESS_MESSAGE")

        reopen_profile(driver)

        assert profile_values(driver) == attempted, (
            f"{test_id}: the attempted profile data were not persisted"
        )

        log_step(
            f"{test_id}: success message shown and updated data retained"
        )

    else:
        try:
            error_messages = wait_validation_messages(driver)
        except TimeoutException:
            take_screenshot(driver, test_id + "_UNEXPECTED_RESULT")

            pytest.fail(
                f"{test_id}: expected a validation error after Save"
            )

        take_screenshot(driver, test_id + "_VALIDATION_ERROR")

        log_step(
            f"{test_id}: actual validation messages = {error_messages!r}"
        )

        # Verify the password mismatch error
        if scenario == "mismatch":
            expected = "The password and confirmation do not match."

            assert any(
                expected in message for message in error_messages
            ), (
                f"{test_id}: expected {expected!r}, "
                f"actual {error_messages!r}"
            )

        # Verify that invalid information was not saved
        assert not visible(driver, L["profile_success"]), (
            "Invalid profile was saved"
        )

        reopen_profile(driver)

        assert profile_values(driver) == before, (
            f"{test_id}: profile changed despite invalid condition"
        )

        log_step(
            f"{test_id}: error shown; persisted profile unchanged"
        )

# Optional positive confirmation check: use a separate disposable account.
# Intentionally changes that account's password; reset it manually before repeat.
@pytest.mark.parametrize("test_id", ["TC-PIM-13-EX-matching_password"])
def test_matching_password(driver, test_id):
    email, password = env("PASSWORD_TEST_EMAIL"), env("PASSWORD_TEST_PASSWORD")
    new_password = env("MATCHING_NEW_PASSWORD", "abc123")
    if not email or not password:
        pytest.skip("BLOCKED: provide separate disposable PASSWORD_TEST_* account in .env")
    if email.casefold() == required("CUSTOMER_EMAIL").casefold():
        pytest.skip("BLOCKED: use a separate account, not the main testing account")
    assert len(new_password) >= 5 and new_password != password, "Use a different valid new password"
    login_customer(driver, email, password)
    select_title(driver)
    fill_valid_profile(driver, password)
    choose_dob(driver, "valid")
    enter_text(driver, L["new_password"], new_password, blur=True)
    enter_text(driver, L["confirmation"], new_password, blur=True)
    click(driver, L["profile_save"])
    wait_visible(driver, L["profile_success"])
    take_screenshot(driver, "TC-PIM-13-EX-matching-password_SUCCESS")
    driver.delete_all_cookies()
    login_customer(driver, email, new_password)
    log_step("TC-PIM-13-EX-matching-password: updated password worked on login; reset disposable account before rerun")
