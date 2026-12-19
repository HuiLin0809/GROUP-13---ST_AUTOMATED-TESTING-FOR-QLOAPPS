from selenium.webdriver.common.by import By

L = {
    # Login is setup, NOT a tested module.
    "customer_email": (By.ID, "email"),
    "customer_password": (By.ID, "passwd"),
    "customer_login_button": (By.ID, "SubmitLogin"),
    "personal_info_link": (By.CSS_SELECTOR, 'a[title="Personal information"], a[href$="/identity"]'),
    "user_dropdown": (By.ID, "user_info_acc"),
    "account_link": (By.CSS_SELECTOR, 'a[title="View my customer account"]'),

    # Personal Information fields
    "social_title": (By.NAME, "id_gender"),
    "social_title_mr": (By.ID, "id_gender1"),
    "social_title_mrs": (By.ID, "id_gender2"),
    "first_name": (By.ID, "firstname"),
    "last_name": (By.ID, "lastname"),
    "email": (By.ID, "email"),
    "phone": (By.ID, 'phone'),
    "dob_day": (By.ID, "days"),  
    "dob_month": (By.ID, "months"),  
    "dob_year": (By.ID, "years"),  
    "current_password": (By.ID, "old_passwd"),  
    "new_password": (By.ID, "passwd"), 
    "confirmation": (By.ID, "confirmation"), 
    "profile_save": (By.NAME, "submitIdentity"),
    "profile_success": (By.CSS_SELECTOR, "p.alert.alert-success"),
    "profile_error": (By.CSS_SELECTOR, "div.alert.alert-danger"),
    "error_details": (By.CSS_SELECTOR, "div.alert.alert-danger li"),
}

VALID_CLASSES = {"form-ok", "has-success", "is-valid"}
INVALID_CLASSES = {"form-error", "has-error", "is-invalid"}
