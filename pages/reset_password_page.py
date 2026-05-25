import allure

from pages.base_page import BasePage
from locators.locators_reset_password_page import ResetPasswordLocators
from data.urls import RESET_PASSWORD_URL


class ResetPasswordPage(BasePage):

    @allure.step('Открыть страницу сброса пароля')
    def open(self):
        super().open(RESET_PASSWORD_URL)

    @allure.step('Нажать кнопку показать/скрыть пароль')
    def click_show_hide_password(self):
        self.click(ResetPasswordLocators.SHOW_HIDE_BUTTON)

    @allure.step('Проверить, что поле пароля активно (подсвечено)')
    def is_password_input_active(self):
        """
        После клика по иконке глаза браузер фокусирует поле пароля.
        Проверка делегирована методу is_element_focused из BasePage —
        прямого обращения к driver здесь нет.
        """
        return self.is_element_focused(ResetPasswordLocators.PASSWORD_INPUT)
