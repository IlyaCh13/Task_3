import allure

from pages.base_page import BasePage
from locators.locators_login_page import LoginPageLocators
from data.urls import LOGIN_URL


class LoginPage(BasePage):

    @allure.step('Открыть страницу входа')
    def open(self):
        super().open(LOGIN_URL)

    @allure.step('Ввести email')
    def fill_email(self, email):
        self.fill(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step('Ввести пароль')
    def fill_password(self, password):
        self.fill(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step('Нажать кнопку "Войти"')
    def click_login_button(self):
        self.click(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Кликнуть по ссылке "Забыли пароль?"')
    def click_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    @allure.step('Войти с email и паролем')
    def login(self, email, password):
        self.fill_email(email)
        self.fill_password(password)
        self.click_login_button()
