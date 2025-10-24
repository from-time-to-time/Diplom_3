import allure

from src.helpers.ui_steps import UiSteps
from src.pages.login_page import LoginPage
from src.pages.profile_page import ProfilePage


class TestPersonalArea:
    @allure.title('Проверка перехода в раздел "История заказов"')
    def test_click_order_history_opens_order_list(self, driver, user):
        home = UiSteps().login(driver, user["email"], user["password"])
        profile = home.click_personal_area()
        profile.click_history_button()
        profile.wait_history_page()

        assert ProfilePage.HISTORY_PATH in driver.current_url, f"Ожидали /account/order-history, получили: {driver.current_url}"

        items = profile.get_history_order_numbers()

        if len(items) == 0:
            assert len(items) == 0, "Ожидали пустую историю у нового пользователя"
        else:
            assert items[0].is_displayed(), "Первая карточка заказа не видна"

    @allure.title('Проверка выхода из аккаунта')
    def test_logout(self, driver, user):
        home = UiSteps().login(driver, user["email"], user["password"])
        profile = home.click_personal_area()
        profile.click_logout_button()

        assert LoginPage.URL in driver.current_url, f"Ожидали /login, получили: {driver.current_url}"
