import allure

from pages.base_page import BasePage
from locators.locators_forgot_password_page import ForgotPasswordLocators
from data.urls import FORGOT_PASSWORD_URL


class ForgotPasswordPage(BasePage):

    @allure.step('Открыть страницу восстановления пароля')
    def open(self):
        super().open(FORGOT_PASSWORD_URL)

    @allure.step('Ввести email для восстановления')
    def fill_email(self, email):
        self.fill(ForgotPasswordLocators.EMAIL_INPUT, email)

    @allure.step('Нажать кнопку "Восстановить"')
    def click_restore(self):
        self.click(ForgotPasswordLocators.RESTORE_BUTTON)
