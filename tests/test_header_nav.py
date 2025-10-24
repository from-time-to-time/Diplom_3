import allure

from src.helpers.ui_steps import UiSteps
from src.pages.home_page import HomePage
from src.pages.order_feed_page import OrderFeedPage
from src.pages.profile_page import ProfilePage


class TestHeaderNav:
    @allure.title('Проверка перехода на главную при нажатии на раздел "Конструктор" в шапке')
    def test_click_constructor_navigates_home(self, driver):
        home = HomePage(driver).open()
        page = home.click_constructor()
        page.wait_url_contains(HomePage.URL)

        assert page.get_current_url() == HomePage.URL

    @allure.title('Проверка перехода на страницу профиля при нажатии на раздел "Личный кабинет" в шапке')
    def test_click_personal_area_opens_profile(self, driver, user):
        home = UiSteps().login(driver, user["email"], user["password"])
        page = home.click_personal_area()
        page.wait_url_contains(ProfilePage.URL)

        assert ProfilePage.URL == page.get_current_url()

    @allure.title('Проверка перехода на страницу заказов при нажатии на раздел "Лента заказов" в шапке')
    def test_click_order_feed_navigates_to_order_feed(self, driver):
        home = HomePage(driver).open()
        page = home.click_order_feed()
        page.wait_url_contains(OrderFeedPage.URL)

        assert OrderFeedPage.URL == page.get_current_url()
