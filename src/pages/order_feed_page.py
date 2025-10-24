import allure
from selenium.webdriver.support import expected_conditions as EC

from src.config import Config
from src.locators.order_feed_locators import OrderFeedLocators as O
from src.pages.base_page import BasePage


class OrderFeedPage(BasePage):
    URL = f"{Config.BASE_URL}feed"

    @allure.step('Ожидаем загрузку ленты')
    def wait_list_of_orders(self):
        self.wait.until(EC.presence_of_element_located(O.ORDER_LIST))
        self.wait.until(EC.visibility_of_element_located(O.ALL_ORDER_COUNT))
        self.wait.until(EC.visibility_of_element_located(O.TODAY_ORDER_COUNT))
        return self

    @allure.step("Собираем номера видимых заказов из ленты")
    def get_feed_order_numbers(self) -> set[int]:
        ul = self.wait.until(EC.visibility_of_element_located(O.ORDER_LIST))
        items = ul.find_elements(*O.ORDER_ITEM)
        numbers = set()
        for el in items:
            try:
                p = el.find_element(*O.ORDER_NUMBER_IN_ITEM)
                raw = (p.text or p.get_attribute("textContent") or "").strip()
                digits = ''.join(ch for ch in raw if ch.isdigit())
                if digits:
                    numbers.add(int(digits))
            except Exception:
                pass
        return numbers

    @allure.step('Получаем значения счетчиков кол-ва заказов "За все время" и "За сегодня"')
    def get_counts(self) -> tuple[int, int]:
        all_ = int(self.wait.until(EC.visibility_of_element_located(O.ALL_ORDER_COUNT)).text.replace(" ", ""))
        today = int(self.wait.until(EC.visibility_of_element_located(O.TODAY_ORDER_COUNT)).text.replace(" ", ""))
        return all_, today

    @allure.step('Ожидаем отображение списка "В работе"')
    def wait_preparing_list(self):
        return self.wait.until(EC.visibility_of_element_located(O.PREPARING_LIST))

    @allure.step('Получаем все номера заказов из списка "В работе"')
    def get_preparing_orders(self) -> set[int]:
        self.wait.until(EC.visibility_of_element_located(O.PREPARING_LIST))
        self.wait.until(EC.visibility_of_element_located(O.PREPARING_ORDER))
        els = self.driver.find_elements(*O.PREPARING_ORDER)
        nums = set()
        for el in els:
            raw = (el.text or el.get_attribute("textContent") or "").strip()
            digits = "".join(ch for ch in raw if ch.isdigit())
            if digits:
                nums.add(int(digits))
        return nums

    @allure.step("Кликаем на первый заказ")
    def click_first_order(self):
        item = self.wait.until(EC.element_to_be_clickable(O.ORDER_ITEM))
        self.scroll_into_view(item)
        item.click()
        return self

    @allure.step('Ожидаем появления модального окна c информацией о заказе')
    def wait_order_modal(self):
        el = self.wait.until(EC.visibility_of_element_located(O.MODAL))
        self.wait.until(EC.visibility_of_element_located(O.ORDER_NUMBER))
        self.wait.until(EC.visibility_of_element_located(O.TITLE))
        self.wait.until(EC.visibility_of_element_located(O.COMPOSE_TITLE))
        self.wait.until(EC.visibility_of_element_located(O.COMPOSE_LIST))
        self.wait.until(EC.visibility_of_element_located(O.FINAL_PRICE))
        self.wait.until(EC.visibility_of_element_located(O.TIME))
        return el
