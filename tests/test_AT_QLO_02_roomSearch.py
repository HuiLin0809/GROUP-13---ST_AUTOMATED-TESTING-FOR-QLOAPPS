from config import env
from locators import L
from helpers import wait_visible, click, take_screenshot, log_step
from pages.common import open_home

def test_search_rooms_using_valid_dates(driver):
    open_home(driver)
    wait_visible(driver, L["destination"]).send_keys(env("DESTINATION", "Kuala Lumpur"))

    # This assumes the date inputs accept text in the configured format.
    # If QloApps uses a calendar widget, replace these lines with calendar clicks.
    check_in = wait_visible(driver, L["check_in"])
    check_in.clear()
    check_in.send_keys(env("CHECK_IN", "2027-01-20"))

    check_out = wait_visible(driver, L["check_out"])
    check_out.clear()
    check_out.send_keys(env("CHECK_OUT", "2027-01-22"))

    wait_visible(driver, L["adults"]).send_keys(env("ADULTS", "2"))
    click(driver, L["search_button"])

    results = wait_visible(driver, L["search_results"])
    assert results.is_displayed(), "Room search results were not displayed."
    take_screenshot(driver, "AT-QLO-02_room_search")
    log_step("AT-QLO-02 passed: search results were displayed.")
