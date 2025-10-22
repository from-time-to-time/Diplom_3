from src.pages.home_page import HomePage
from src.pages.profile_page import ProfilePage
from src.config import Config
from src.helpers.ui_steps import UiSteps
import allure

class TestHeaderNav:
    @allure.title('Проверка перехода на главную при нажатии на раздел "Конструктор" в шапке')
    def test_click_constructor_navigates_home(self, driver):
        home = HomePage(driver).open()
        home.click_constructor()

        assert Config.BASE_URL in driver.current_url

    @allure.title('Проверка перехода на страницу профиля при нажатии на раздел "Личный кабинет" в шапке')
    def test_click_personal_area_opens_profile(self, driver, user):
        home = UiSteps().login(driver, user["email"], user["password"])
        home.click_personal_area()

        assert ProfilePage.URL in driver.current_url

    @allure.title('Проверка перехода на страницу заказов при нажатии на раздел "Лента заказов" в шапке')
    def test_click_order_feed_navigates_to_order_feed(self, driver):
        home = HomePage(driver).open()
        home.click_order_feed()

        assert "/feed" in driver.current_url
