import allure

from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage


class TestPasswordRecovery:

    @allure.title('Переход на страницу восстановления пароля по кнопке "Восстановить пароль"')
    @allure.description('Клик по "Забыли пароль?" на странице входа переходит на /forgot-password')
    def test_navigate_to_forgot_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_forgot_password()
        login_page.wait_for_url_contains('forgot-password')

        assert 'forgot-password' in driver.current_url

    @allure.title('Ввод почты и клик "Восстановить" перенаправляет на страницу сброса пароля')
    @allure.description('После ввода email и нажатия "Восстановить" происходит редирект на /reset-password')
    def test_enter_email_and_click_restore(self, driver):
        forgot_page = ForgotPasswordPage(driver)
        forgot_page.open()
        forgot_page.fill_email('test@test.com')
        forgot_page.click_restore()
        forgot_page.wait_for_url_contains('reset-password')

        assert 'reset-password' in driver.current_url

    @allure.title('Клик по кнопке показать/скрыть пароль подсвечивает поле ввода')
    @allure.description('После клика по иконке глаза поле пароля получает активный стиль (подсвечивается)')
    def test_password_field_highlighted_after_show_hide_click(self, driver):
        # Проходим через forgot-password, чтобы корректно попасть на reset-password
        forgot_page = ForgotPasswordPage(driver)
        forgot_page.open()
        forgot_page.fill_email('test@test.com')
        forgot_page.click_restore()

        reset_page = ResetPasswordPage(driver)
        reset_page.wait_for_url_contains('reset-password')
        reset_page.click_show_hide_password()

        assert reset_page.is_password_input_active()
