from config import env, money
from locators import L
from helpers import wait_visible, click, take_screenshot, log_step, parse_money
from pages.common import open_home

def test_verify_cart_total_calculation(driver):
    open_home(driver)

    # This test assumes the booking path begins from the room search page.
    # Adapt the navigation and room selection to your installation.
    wait_visible(driver, L["destination"]).send_keys(env("DESTINATION", "Kuala Lumpur"))

    ci = wait_visible(driver, L["check_in"])
    ci.clear()
    ci.send_keys(env("CHECK_IN", "2027-01-20"))

    co = wait_visible(driver, L["check_out"])
    co.clear()
    co.send_keys(env("CHECK_OUT", "2027-01-22"))

    wait_visible(driver, L["adults"]).send_keys(env("ADULTS", "2"))
    click(driver, L["search_button"])
    click(driver, L["room_select_or_book"])

    qty = wait_visible(driver, L["room_quantity"])
    qty.clear()
    qty.send_keys(env("ROOM_QUANTITY", "1"))
    click(driver, L["add_to_cart"])

    displayed_room = parse_money(wait_visible(driver, L["room_price"]).text)
    displayed_tax = parse_money(wait_visible(driver, L["tax"]).text)
    displayed_fee = parse_money(wait_visible(driver, L["convenience_fee"]).text)
    displayed_total = parse_money(wait_visible(driver, L["total_price"]).text)

    # This simple formula is valid only if the displayed components are
    # the complete components of the final total. Adjust for discounts,
    # per-night pricing, room quantity and QloApps tax rules.
    expected_total = round(displayed_room + displayed_tax + displayed_fee, 2)
    assert abs(displayed_total - expected_total) <= 0.01, (
        f"Total mismatch: expected {expected_total:.2f}, got {displayed_total:.2f}"
    )
    take_screenshot(driver, "AT-QLO-03_cart_total")
    log_step("AT-QLO-03 passed: displayed total matched the component sum.")
