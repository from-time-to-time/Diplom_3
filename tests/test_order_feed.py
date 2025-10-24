import allure

from src.helpers.ui_steps import UiSteps


class TestOrderFeed:

    @allure.title('Проверка открытия модального окна с информацией о заказе')
    def test_feed_order_modal_opens(self, driver, user):
        steps = UiSteps()
        home = steps.login(driver, user["email"], user["password"])
        steps.place_order_quick(home)
        feed = home.click_order_feed()
        feed.wait_list_of_orders()
        feed.click_first_order()
        modal = feed.wait_order_modal()

        assert modal.is_displayed(), "Модалка заказа не появилась"

    @allure.title('Проверка увеличения счетчиков кол-ва заказов при создании нового заказа')
    def test_feed_counters_increase_after_order(self, driver, user):
        steps = UiSteps()
        home = steps.login(driver, user["email"], user["password"])
        feed = home.click_order_feed()
        feed.wait_list_of_orders()
        # запомнить изначальные значения каунтеров
        all_before, today_before = feed.get_counts()

        # оформить заказ
        driver.back()
        UiSteps().place_order_quick(home)

        # вернуться в ленту заказов и перепроверить
        feed = home.click_order_feed()
        feed.wait_list_of_orders()
        all_after, today_after = feed.get_counts()

        assert all_after > all_before, 'Счетчик "Выполнено за все время" не увеличился'

        assert today_after >= today_before + 1, 'Счетчик "Выполнено за сегодня" не увеличился'

    @allure.title('Проверка отображения созданного заказа в разделе "В работе"')
    def test_order_appears_in_progress(self, driver, user):
        steps = UiSteps()
        home = steps.login(driver, user["email"], user["password"])
        order_no = steps.place_order_quick(home)
        feed = home.click_order_feed()
        feed.wait_list_of_orders()
        feed.wait_preparing_list()
        order = feed.get_preparing_orders()

        assert order_no in order, f"Номера {order_no} нет в 'В работе'."

    @allure.title('Проверка отображения заказов пользователя из профиля в ленте заказов')
    def test_order_from_history_in_feed(self, driver, user):
        steps = UiSteps()
        home = steps.login(driver, user["email"], user["password"])
        order_no = steps.place_order_quick(home)
        profile = home.click_personal_area()
        profile.click_history_button()
        profile.wait_history_page()
        history_numbers = profile.get_history_order_numbers()

        assert order_no in history_numbers, "Заказ не попал в историю заказов в профиле"

        feed = profile.click_order_feed()
        feed.wait_list_of_orders()
        feed_numbers = feed.get_feed_order_numbers()

        assert order_no in feed_numbers, f"Номер {order_no} не найден в ленте заказов"
