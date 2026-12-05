from datetime import datetime
from config import env
from locators import L
from helpers import wait_visible, click, take_screenshot, log_step
from pages.common import login_admin

def test_create_room_type(driver):
    login_admin(driver)
    click(driver, L["room_type_menu"])
    click(driver, L["add_room_type"])

    room_name = f'{env("ROOM_TYPE_PREFIX", "AutoRoom")}_{datetime.now():%Y%m%d_%H%M%S}'

    wait_visible(driver, L["room_type_name"]).send_keys(room_name)
    wait_visible(driver, L["room_type_price"]).send_keys(env("ROOM_TYPE_PRICE", "100.00"))
    wait_visible(driver, L["max_adults"]).send_keys(env("MAX_ADULTS", "2"))
    wait_visible(driver, L["max_children"]).send_keys(env("MAX_CHILDREN", "1"))
    wait_visible(driver, L["max_occupancy"]).send_keys(env("MAX_OCCUPANCY", "3"))

    # Bed type may be a native <select> or custom widget. Configure the
    # locator and interaction according to the inspected HTML.
    bed_value = env("BED_TYPE_VALUE", "")
    if bed_value:
        bed_element = wait_visible(driver, L["bed_type"])
        from selenium.webdriver.support.ui import Select
        Select(bed_element).select_by_value(bed_value)

    # If room_features matches multiple checkboxes, use find_elements and
    # select the intended options according to your actual form.
    features = driver.find_elements(*L["room_features"])
    for feature in features:
        if not feature.is_selected() and feature.is_displayed():
            feature.click()

    click(driver, L["room_type_save"])
    success = wait_visible(driver, L["room_type_success"])
    assert success.is_displayed(), "Room type success message was not displayed."

    listing = wait_visible(driver, L["room_type_list"]).text
    assert room_name in listing, f"Created room type {room_name!r} not found in list."
    take_screenshot(driver, "AT-QLO-04_room_type_created")
    log_step(f"AT-QLO-04 passed: created room type {room_name}.")
