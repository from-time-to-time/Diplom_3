from selenium.webdriver.common.by import By

class ForgotPageLocators:
    EMAIL = (By.CSS_SELECTOR, "input[class *= 'input__textfield']")
    RECOVER_BUTTON = (By.XPATH, "(//button[contains(@class, 'button') and contains(text(), 'Восстановить')])")