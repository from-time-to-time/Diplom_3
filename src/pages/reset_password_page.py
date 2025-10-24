import allure
from selenium.webdriver.support import expected_conditions as EC

from src.config import Config
from src.locators.reset_password_page_locators import ResetPageLocators as R
from src.pages.base_page import BasePage


class ResetPasswordPage(BasePage):
    URL = f"{Config.BASE_URL}reset-password"

    @allure.step('Ждем пока появится поле "Пароль"')
    def password_box(self):
        return self.wait.until(EC.visibility_of_element_located(R.PASSWORD_BOX))

    @allure.step('Нажимаем на иконку глаза')
    def click_eye_icon(self):
        self.wait.until(EC.element_to_be_clickable(R.EYE)).click()
        self.wait.until(EC.text_to_be_present_in_element_attribute(R.PASSWORD_BOX, "class", "input_status_active"))
        return self
