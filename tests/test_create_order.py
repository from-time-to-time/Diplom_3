import allure

from src.helpers.ui_steps import UiSteps


class TestCreateOrder:
    @allure.title('Проверка создания заказа авторизованным пользователем')
    def test_logged_user_can_place_order(self, driver, user):
        steps = UiSteps()
        home = steps.login(driver, user["email"], user["password"])
        order_no = steps.place_order_quick(home)

        assert order_no > 0, "Заказ не был создан"
