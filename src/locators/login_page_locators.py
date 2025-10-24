from selenium.webdriver.common.by import By

class LoginPageLocators:
    EMAIL = (By.XPATH, "(//label[contains(text(), 'Email')]/following-sibling::input[contains(@class, 'input__textfield')])")
    PASSWORD = (By.XPATH, "(//label[contains(text(), 'Пароль')]/following-sibling::input[contains(@class, 'input__textfield')])")
    LOGIN_BUTTON = (By.XPATH, "(//button[contains(@class, 'button') and contains(text(), 'Войти')])")
    FORGOT_PASSWORD_BUTTON = (By.XPATH, "//a[contains(@href, '/forgot-password')]")



