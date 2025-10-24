from selenium.webdriver.common.by import By

class ResetPageLocators:
    EYE = (By.CSS_SELECTOR, "div[class*='input__icon']")
    PASSWORD_BOX = By.XPATH, "(//label[text()='Пароль']/ancestor::div[contains(@class,'input__container')]//div[contains(@class,'input_type_password') or contains(@class,'input_type_text')])"
