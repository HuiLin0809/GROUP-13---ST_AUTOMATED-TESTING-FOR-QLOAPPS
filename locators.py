from selenium.webdriver.common.by import By

L = {
    # Common customer authentication/profile flow
    "customer_email": (By.ID, "email"),
    "customer_password": (By.ID, "passwd"),
    "customer_login_button": (By.ID, "SubmitLogin"),
    "personal_info_link": (By.CSS_SELECTOR, 'a[title="Personal information"]'),
    "first_name": (By.ID, "firstname"),
    "last_name": (By.ID, "lastname"),
    "profile_save": (By.NAME, "submitIdentity"),
    "profile_success": (By.CSS_SELECTOR, "p.alert.alert-success"),
    "name_validation": (By.CSS_SELECTOR, "div.alert.alert-danger"),
    "error_details": (By.CSS_SELECTOR, "div.alert.alert-danger li"),

    # Room search
    "check_in": (By.ID, "check_in_time"),
    "check_out": (By.ID, "check_out_time"),
    "adults": (By.NAME, "occupancy[0][adults]"),
    "adults_plus": (By.CSS_SELECTOR, "a.occupancy_quantity_up"),
    "adults_minus": (By.CSS_SELECTOR, "a.occupancy_quantity_down"),
    "search_button": (By.ID, "search_room_submit"),
    "search_results": (By.ID, "category_data_cont"),

    # Cart information
    "cart_block": (By.CSS_SELECTOR, "div.cart_block"),
    "cart_room_name": (By.CSS_SELECTOR, "a.cart_block_product_name"),
    "cart_room_price": (By.CSS_SELECTOR, ".cart-info-sec .price"),
    "cart_room_quantity": (By.CSS_SELECTOR, ".quantity.product_info_data"),
    "cart_duration": (By.CSS_SELECTOR, ".rooms_remove_container td:nth-child(1)"),
    "cart_date_quantity": (By.CSS_SELECTOR, ".num_rooms_in_date"),
    "cart_total_taxes": (By.CSS_SELECTOR, ".ajax_cart_total_taxes_cost"),
    "cart_total_price": (By.CSS_SELECTOR, ".ajax_cart_total"),
    "checkout_button": (By.ID, "button_order_cart"),

    # Admin login and room type management
    "admin_email": (By.ID, "email"),
    "admin_password": (By.ID, "passwd"),
    "admin_login_button": (By.NAME, "submitLogin"),
    "room_type_menu": (By.CSS_SELECTOR, "subtab-AdminProducts a"),
    "add_room_type": (By.ID, "page-header-desc-product-new_product"),
    "room_type_name": (By.ID, "name_1"),
    "pre_tax_retail_price": (By.ID, "priceTE"),
    # Bed Type
    "bed_type_option": (By.NAME, "feature_values[1][]"),
    "bed_type_single": (By.XPATH, "//ul[@id='room-type-features-tree']//label[normalize-space()='Single']/preceding-sibling::input"),
    "bed_type_double": (By.XPATH, "//ul[@id='room-type-features-tree']//label[normalize-space()='Double']/preceding-sibling::input"),
    "bed_type_king": (By.XPATH, "//ul[@id='room-type-features-tree']//label[normalize-space()='King']/preceding-sibling::input"),
    # Room Features
    "room_features_tree": (By.ID, "room-type-features-tree"),
    "room_feature_options": (By.CSS_SELECTOR, "#room-type-features-tree input[name^='feature_values[']"),
    "room_feature_categories": (By.CSS_SELECTOR, "#room-type-features-tree input[name='feature_value_parents[]']"),
    "max_adults": (By.ID, "max_adults"),
    "max_children": (By.ID, "max_children"),
    "max_occupancy": (By.ID, "max_guests"),
    "room_type_save": (By.NAME, "submitAddproduct"),
    "room_type_success": (By.CSS_SELECTOR, "div.bootstrap div.alert.alert-success")
}
