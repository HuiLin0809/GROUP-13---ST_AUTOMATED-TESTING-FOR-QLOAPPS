from config import env
from locators import L
from helpers import wait_visible, click, take_screenshot, log_step
from pages.common import login_customer

def test_update_customer_personal_information(driver):
    login_customer(driver)
    click(driver, L["personal_info_link"])

    first = env("PROFILE_FIRST_NAME", "AutomationFirst")
    last = env("PROFILE_LAST_NAME", "AutomationLast")

    wait_visible(driver, L["first_name"]).clear()
    wait_visible(driver, L["first_name"]).send_keys(first)
    wait_visible(driver, L["last_name"]).clear()
    wait_visible(driver, L["last_name"]).send_keys(last)
    click(driver, L["profile_save"])

    # Verify by reading the fields after save/reload, not merely the success banner.
    driver.refresh()
    actual_first = wait_visible(driver, L["first_name"]).get_attribute("value")
    actual_last = wait_visible(driver, L["last_name"]).get_attribute("value")
    assert actual_first == first, f"First name mismatch: {actual_first!r}"
    assert actual_last == last, f"Last name mismatch: {actual_last!r}"
    take_screenshot(driver, "AT-QLO-01_profile_updated")
    log_step("AT-QLO-01 passed: customer profile values persisted.")
