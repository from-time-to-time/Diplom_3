import allure
from selenium.webdriver.support import expected_conditions as EC

from src.config import Config
from src.locators.base_page_locators import BasePageLocators as B
from src.locators.login_page_locators import LoginPageLocators as L
from src.pages.base_page import BasePage


class LoginPage(BasePage):
    URL = f"{Config.BASE_URL}login"

    @allure.step("Открыть страницу авторизации")
    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located(L.EMAIL))
        return self

    @allure.step("Ввести email")
    def fill_email(self, email: str):
        el = self.wait_visible(L.EMAIL)
        el.clear()
        el.send_keys(email)
        return self

    @allure.step("Ввести пароль")
    def fill_password(self, password: str):
        el = self.wait_visible(L.PASSWORD)
        el.clear()
        el.send_keys(password)
        return self

    @allure.step("Нажать «Войти»")
    def submit(self):
        from src.pages.home_page import HomePage
        self.wait_clickable(L.LOGIN_BUTTON).click()
        self.wait.until(EC.visibility_of_element_located(B.PERSONAL_AREA_ICON))
        return HomePage(self.driver)

    @allure.step('Нажать на кнопку «Восстановить пароль»')
    def click_forgot_password(self):
        from src.pages.forgot_password_page import ForgotPasswordPage
        self.wait_clickable(L.FORGOT_PASSWORD_BUTTON).click()
        self.wait.until(EC.url_contains(ForgotPasswordPage.URL))
        return ForgotPasswordPage(self.driver)
