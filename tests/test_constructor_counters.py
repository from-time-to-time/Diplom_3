import allure

from src.pages.home_page import HomePage


class TestConstructorCounters:
    @allure.title('Проверка увеличения каунтера ингредиентов после перетаскивания в конструктор')
    def test_counters_increase_after_drag(self, driver):
        home = HomePage(driver).open()
        bun = home.drag_bun(0)
        assert home.get_counter_for(bun) == 2

        sauce = home.drag_sauce(0)
        assert home.get_counter_for(sauce) == 1

        filling = home.drag_filling(0)
        assert home.get_counter_for(filling) == 1
