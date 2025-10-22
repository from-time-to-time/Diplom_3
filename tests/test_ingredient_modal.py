from src.pages.home_page import HomePage
import allure
import pytest
from src.locators.home_page_locators import HomePageLocators as H

class TestIngredientModal:

    @allure.title('Проверка открытия и закрытия модалки с информацией об ингредиенте')
    @pytest.mark.parametrize(
        "wait_method, click_method, label, indices",
        [
            ("wait_buns", "click_on_bun", "Булки", [0, 1]),
            ("wait_sauces", "click_on_sauce", "Соусы", [0, 3]),
            ("wait_fillings", "click_on_filling", "Начинки", [4]),
        ],
        ids=["buns", "sauces", "fillings"]
    )
    @allure.title("Модалка ингредиента из раздела: {label}")
    def test_ingredient_modal_parametrized_indices(self, driver, wait_method, click_method, label, indices):
        home = HomePage(driver).open()

        items = getattr(home, wait_method)()
        assert items, f"В разделе «{label}» нет ингредиентов"

        for i in indices:
            assert i < len(items), f"В разделе «{label}» нет элемента с индексом {i}"
            getattr(home, click_method)(i)

            modal = home.wait_modal_ing()
            assert modal.is_displayed(), "Модалка ингредиента не появилась"

            header = driver.find_element(*H.ING_MODAL_HEADER)
            picture = driver.find_element(*H.ING_MODAL_PICTURE)
            name_el = driver.find_element(*H.ING_NAME)
            nutrients = driver.find_element(*H.NUTRIENTS)
            close_btn = driver.find_element(*H.X_BUTTON)

            assert header.is_displayed(), "Нет заголовка модалки"
            assert picture.is_displayed(), "Нет изображения ингредиента"
            assert name_el.is_displayed(), "Нет названия ингредиента"
            assert nutrients.is_displayed(), "Нет списка КБЖУ"
            assert close_btn.is_displayed(), "Нет кнопки закрытия (крестика)"

            home.close_modal_ing()

            assert home.wait_invisible(H.ING_MODAL), "Модалка не скрылась"