from config import env
from locators import L
from helpers import wait_visible, click, take_screenshot, log_step
from pages.common import open_home

def test_checkout_before_checkin_is_rejected(driver):
    open_home(driver)
    wait_visible(driver, L["destination"]).send_keys(env("DESTINATION", "Kuala Lumpur"))

    # Deliberately use checkout earlier than check-in.
    check_in = wait_visible(driver, L["check_in"])
    check_in.clear()
    check_in.send_keys("2027-01-22")

    check_out = wait_visible(driver, L["check_out"])
    check_out.clear()
    check_out.send_keys("2027-01-20")

    wait_visible(driver, L["adults"]).send_keys(env("ADULTS", "2"))
    click(driver, L["search_button"])

    # Confirm the actual QloApps validation behaviour before selecting
    # the correct validation locator. Some date pickers prevent invalid
    # selection before form submission instead of showing an error banner.
    validation = wait_visible(driver, L["date_validation"])
    assert validation.is_displayed(), "Expected invalid-date validation was not displayed."
    take_screenshot(driver, "AT-QLO-05_invalid_date")
    log_step("AT-QLO-05 passed: invalid checkout date was rejected.")
