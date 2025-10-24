import allure
from selenium.webdriver.support import expected_conditions as EC

from src.config import Config
from src.locators.forgot_password_page_locators import ForgotPageLocators as F
from src.pages.base_page import BasePage


class ForgotPasswordPage(BasePage):
    URL = f"{Config.BASE_URL}forgot-password"

    @property
    def email_input(self):
        return self.wait_visible(F.EMAIL)

    @allure.step('Вводим электронную почту')
    def filling_email(self, email):
        self.wait_visible(F.EMAIL).send_keys(email)
        return self

    @allure.step('Нажимаем на кнопку "Восстановить"')
    def click_recover_password_button(self):
        from src.pages.reset_password_page import ResetPasswordPage
        self.wait.until(EC.element_to_be_clickable(F.RECOVER_BUTTON)).click()
        self.wait.until(EC.url_contains(ResetPasswordPage.URL))
        return ResetPasswordPage(self.driver)
