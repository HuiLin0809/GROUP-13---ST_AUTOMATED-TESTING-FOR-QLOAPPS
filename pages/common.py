"""Customer sign-in and account navigation are test preconditions only."""
from selenium.webdriver.support.ui import WebDriverWait
from config import LOGIN_URL, WAIT_SECONDS, required
from locators import L
from helpers import wait_visible, click, enter_text, visible


def on_profile_page(driver):
    # First name alone could also exist on a registration form.
    return (visible(driver, L["first_name"])
            and visible(driver, L["profile_save"]))


def login_customer(driver, email=None, password=None):
    email = email or required("CUSTOMER_EMAIL")
    password = password or required("CUSTOMER_PASSWORD")
    driver.get(LOGIN_URL)

    if not (on_profile_page(driver)
            or visible(driver, L["personal_info_link"])
            or visible(driver, L["user_dropdown"])
            or visible(driver, L["account_link"])):
        enter_text(driver, L["customer_email"], email)
        enter_text(driver, L["customer_password"], password)
        click(driver, L["customer_login_button"])

    # Login can redirect to Personal Information, My Account, or the home page.
    # Do not wait only for account_link: it is hidden when the dropdown is closed.
    WebDriverWait(driver, WAIT_SECONDS).until(
        lambda d: on_profile_page(d)
        or visible(d, L["personal_info_link"])
        or visible(d, L["user_dropdown"])
        or visible(d, L["account_link"])
    )

    if not on_profile_page(driver):
        if not visible(driver, L["personal_info_link"]):
            if not visible(driver, L["account_link"]):
                click(driver, L["user_dropdown"])
            click(driver, L["account_link"])

        click(driver, L["personal_info_link"])

    wait_visible(driver, L["first_name"])
    wait_visible(driver, L["profile_save"])
