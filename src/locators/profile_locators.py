from selenium.webdriver.common.by import By

class ProfileLocators:
    ORDER_HISTORY_BUTTON = (By.XPATH, "//a[contains(@href, '/account/order-history')]")
    ORDER_HISTORY_LIST = (By.XPATH, "(//ul[contains(@class, 'OrderHistory_profileList')])")
    ORDER_HISTORY_ITEM = (By.CSS_SELECTOR, 'ul[class*="OrderHistory_profileList"] > li')
    ORDER_HISTORY_NUMBER = (By.XPATH, ".//p[contains(@class,'text_type_digits')][starts-with(normalize-space(), '#')]")
    LOGOUT_BUTTON = (By.XPATH, "(//button[contains(@class, 'Account_button') and contains(text(), 'Выход')])")