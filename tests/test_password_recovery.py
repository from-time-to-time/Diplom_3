import allure

from src.pages.forgot_password_page import ForgotPasswordPage
from src.pages.login_page import LoginPage
from src.pages.reset_password_page import ResetPasswordPage


class TestPasswordRecovery:
    @allure.title('Проверка перехода на страницу восстановления пароля при нажатии на кнопку "Восстановить пароль"')
    def test_click_forgot_password_opens_forgot_password_page(self, driver):
        login = LoginPage(driver).open()
        forgot = login.click_forgot_password()

        assert driver.current_url == ForgotPasswordPage.URL, f'Ожидали {ForgotPasswordPage.URL}, получили {driver.current_url}'

        assert forgot.email_input.is_displayed(), 'Поле email на странице восстановления не видно'

    @allure.title('Ввод email и клик на "Восстановить" ведут на страницу ввода нового пароля')
    def test_submit_email_opens_reset_password_page(self, driver, user_email):
        login = LoginPage(driver).open()
        forgot = login.click_forgot_password()
        forgot.filling_email(user_email)
        forgot.click_recover_password_button()

        assert driver.current_url == ResetPasswordPage.URL, f'Ожидали {ResetPasswordPage.URL}, получили {driver.current_url}'

        reset = ResetPasswordPage(driver)
        assert reset.password_box().is_displayed(), 'Нет поля пароля на странице сброса'

    @allure.title('Клик на иконку глаза делает поле ввод пароля активным')
    def test_click_eye_activates_field(self, driver, user_email):
        login = LoginPage(driver).open()
        forgot = login.click_forgot_password()
        forgot.filling_email(user_email)
        forgot.click_recover_password_button()

        reset = ResetPasswordPage(driver)
        reset.password_box()
        reset.click_eye_icon()

        classes = (reset.password_box().get_attribute("class"))
        assert "input_status_active" in classes, f'Ожидали класс input_status_active, получили: {classes}'
