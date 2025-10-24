import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from src.config import Config
from src.locators.base_page_locators import BasePageLocators as B


class BasePage:
    def __init__(self, driver, timeout=Config.TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step('Открываем главную страницу сайта')
    def open(self, url=None):
        if url is None:
            url = Config.BASE_URL
        self.driver.get(url)
        return self

    @allure.step('Ищем элемент по локатору')
    def find(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Ожидаем, пока элемент станет видимым')
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Ожидаем, пока элемент станет невидимым')
    def wait_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step('Ожидаем, пока элемент станет кликабельным')
    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step('Нажимаем на элемент')
    def click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        el.click()
        return el

    @allure.step('Скроллим страницу к элементу')
    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Получаем текущий url страницы')
    def get_current_url(self) -> str:
        return self.driver.current_url

    @allure.step('Ожидаем, что URL будет содержать подстроку')
    def wait_url_contains(self, fragment: str):
        self.wait.until(EC.url_contains(fragment))
        return self

    # ===== Навигация по хедеру =====

    @allure.step('Переходим в «Ленту заказов»')
    def click_order_feed(self) -> "OrderFeedPage":
        from .order_feed_page import OrderFeedPage
        self.wait_visible(B.ORDER_FEED_ICON)
        self.wait_clickable(B.ORDER_FEED_ICON).click()
        self.wait.until(EC.url_contains(OrderFeedPage.URL))
        return OrderFeedPage(self.driver)

    @allure.step('Переходим в «Личный кабинет»')
    def click_personal_area(self) -> "ProfilePage":
        from .profile_page import ProfilePage
        self.wait_visible(B.PERSONAL_AREA_ICON)
        self.wait_clickable(B.PERSONAL_AREA_ICON).click()
        self.wait.until(EC.url_contains(ProfilePage.URL))
        return ProfilePage(self.driver)

    @allure.step('Переходим в «Конструктор»')
    def click_constructor(self) -> "HomePage":
        from .home_page import HomePage
        self.wait_visible(B.CONSTRUCTOR_ICON)
        self.wait_clickable(B.CONSTRUCTOR_ICON).click()
        self.wait.until(EC.url_contains(HomePage.URL))
        return HomePage(self.driver)
