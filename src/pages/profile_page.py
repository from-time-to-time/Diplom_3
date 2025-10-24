import allure
from selenium.webdriver.support import expected_conditions as EC

from src.config import Config
from src.locators.profile_locators import ProfileLocators as P
from src.pages.base_page import BasePage


class ProfilePage(BasePage):
    URL = f"{Config.BASE_URL}account/profile"
    HISTORY_PATH = "account/order-history"

    @allure.step("Кликаем на кнопку 'История заказов'")
    def click_history_button(self):
        self.wait.until(EC.element_to_be_clickable(P.ORDER_HISTORY_BUTTON)).click()
        return self

    @allure.step("Ждем отображение раздела 'История заказов'")
    def wait_history_page(self):
        self.wait.until(EC.url_contains(self.HISTORY_PATH))
        self.wait.until(EC.presence_of_element_located(P.ORDER_HISTORY_LIST))
        return self

    @allure.step("Ждем историю заказов и собираем номера")
    def get_history_order_numbers(self) -> list[int]:
        self.wait.until(EC.presence_of_element_located(P.ORDER_HISTORY_LIST))
        items = self.driver.find_elements(*P.ORDER_HISTORY_ITEM)
        numbers: list[int] = []
        for li in items:
            try:
                t = (li.find_element(*P.ORDER_HISTORY_NUMBER).text or "").strip()
                digits = "".join(ch for ch in t if ch.isdigit())
                if digits:
                    numbers.append(int(digits))
            except Exception:
                continue
        return numbers

    @allure.step("Кликаем на кнопку 'Выход'")
    def click_logout_button(self):
        from src.pages.login_page import LoginPage
        self.wait.until(EC.element_to_be_clickable(P.LOGOUT_BUTTON)).click()
        self.wait.until(EC.url_contains(LoginPage.URL))
        return LoginPage(self.driver)
