from src.pages.login_page import LoginPage
from src.pages.home_page import HomePage

class UiSteps:
    def login(self, driver, email, password) -> HomePage:
        return (LoginPage(driver)
                .open()
                .fill_email(email)
                .fill_password(password)
                .submit())

    def place_order_quick(self, home: HomePage) -> int:
        home.drag_bun(0); home.drag_sauce(0); home.drag_filling(0)
        home.click_order_button()
        home.wait_order_modal()
        order_number = home.get_order_number()
        home.close_modal_order()
        return order_number
