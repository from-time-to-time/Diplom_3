import allure
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC

from src.config import Config
from src.locators.home_page_locators import HomePageLocators as H
from src.pages.base_page import BasePage


class HomePage(BasePage):
    URL = Config.BASE_URL

    @allure.step('Дожидаемся загрузки булок')
    def wait_buns(self):
        return self.wait.until(EC.presence_of_all_elements_located(H.BUN))

    @allure.step('Нажимаем на булку')
    def click_on_bun(self, index: int):
        bun = self.wait_buns()[index]
        self.scroll_into_view(bun)
        self.wait.until(EC.element_to_be_clickable(bun)).click()
        return bun

    @allure.step('Дожидаемся загрузки соусов')
    def wait_sauces(self):
        return self.wait.until(EC.presence_of_all_elements_located(H.SAUCE))

    @allure.step('Нажимаем на соус')
    def click_on_sauce(self, index: int):
        sauce = self.wait_sauces()[index]
        self.scroll_into_view(sauce)
        self.wait.until(EC.element_to_be_clickable(sauce)).click()
        return sauce

    @allure.step('Дожидаемся загрузки начинок')
    def wait_fillings(self):
        return self.wait.until(EC.presence_of_all_elements_located(H.FILLING))

    @allure.step('Нажимаем на начинку')
    def click_on_filling(self, index: int):
        filling = self.wait_fillings()[index]
        self.scroll_into_view(filling)
        self.wait.until(EC.element_to_be_clickable(filling)).click()
        return filling

    @allure.step('Ожидаем появления модального окна с информацией об ингредиенте')
    def wait_modal_ing(self):
        el = self.wait.until(EC.visibility_of_element_located(H.ING_MODAL))
        self.wait.until(EC.visibility_of_element_located(H.ING_MODAL_HEADER))
        self.wait.until(EC.visibility_of_element_located(H.ING_MODAL_PICTURE))
        self.wait.until(EC.visibility_of_element_located(H.ING_NAME))
        self.wait.until(EC.visibility_of_element_located(H.NUTRIENTS))
        return el

    @allure.step('Закрываем модальное окно с информацией об ингредиенте кликом на крестик')
    def close_modal_ing(self):
        self.wait.until(EC.element_to_be_clickable(H.X_BUTTON)).click()
        self.wait.until(EC.invisibility_of_element_located(H.ING_MODAL))
        return self

    @allure.step('Ожидаем отображения зоны конструктора')
    def constructor_drop(self):
        return self.wait.until(EC.visibility_of_element_located(H.CONSTRUCTOR_DROP_ZONE))

    @allure.step('Перетаскиваем ингредиент в конструктор заказа')
    def drag_to_constructor(self, source_el):
        target = self.constructor_drop()
        ActionChains(self.driver) \
            .scroll_to_element(source_el) \
            .move_to_element(source_el) \
            .click_and_hold(source_el) \
            .pause(0.1) \
            .move_to_element(target) \
            .pause(0.1) \
            .release() \
            .perform()

    @allure.step('Ищем каунтер конкретного ингредиента')
    def get_counter_for(self, ingredient_el) -> int:
        try:
            el = ingredient_el.find_element(*H.COUNTER)
            return int(el.text)
        except NoSuchElementException:
            return 0

    @allure.step('Перетаскиваем булку в конструктор заказа')
    def drag_bun(self, index: int = 0):
        bun = self.wait_buns()[index]
        self.drag_to_constructor(bun)
        self.wait.until(lambda d: self.get_counter_for(bun) == 2)
        return bun

    @allure.step('Перетаскиваем соус в конструктор заказа')
    def drag_sauce(self, index: int = 0):
        sauce = self.wait_sauces()[index]
        self.drag_to_constructor(sauce)
        self.wait.until(lambda d: self.get_counter_for(sauce) == 1)
        return sauce

    @allure.step('Перетаскиваем начинку в конструктор заказа')
    def drag_filling(self, index: int = 0):
        filling = self.wait_fillings()[index]
        self.drag_to_constructor(filling)
        self.wait.until(lambda d: self.get_counter_for(filling) == 1)
        return filling

    @allure.step('Нажимаем на кнопку "Оформить заказ"')
    def click_order_button(self):
        return self.wait.until(EC.element_to_be_clickable(H.ORDER_BUTTON)).click()

    @allure.step('Ожидаем отображения модального окна с номером заказа')
    def wait_order_modal(self):
        self.wait.until(EC.visibility_of_element_located(H.ORDER_MODAL))
        self.wait.until(EC.visibility_of_element_located(H.ORDER_NUMBER))
        return self

    @allure.step('Получаем номер заказа из модалки')
    def get_order_number(self) -> int:
        try:
            self.wait.until(EC.visibility_of_element_located(H.ORDER_LOADER))
            self.wait.until(EC.invisibility_of_element_located(H.ORDER_LOADER))
        except Exception:
            pass
        el = self.wait.until(EC.visibility_of_element_located(H.ORDER_NUMBER))
        return int((el.text or el.get_attribute("textContent")))

    @allure.step('Закрываем модальное окно с информацией о заказе кликом на крестик')
    def close_modal_order(self):
        self.wait.until(EC.element_to_be_clickable(H.ORDER_CLOSE_BUTTON)).click()
        self.wait.until(EC.invisibility_of_element_located(H.ORDER_MODAL))
        return self
