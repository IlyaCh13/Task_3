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
        Проверяем через document.activeElement — надёжнее чем проверять CSS-класс.
        После клика по иконке глаза браузер фокусирует поле ввода пароля.
        """
        input_el = self.find_element(ResetPasswordLocators.PASSWORD_INPUT)
        return self.driver.execute_script(
            'return document.activeElement === arguments[0]', input_el
        )
