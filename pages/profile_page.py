import allure

from pages.base_page import BasePage
from locators.locators_profile_page import ProfilePageLocators
from data.urls import PROFILE_URL


class ProfilePage(BasePage):

    @allure.step('Открыть страницу профиля')
    def open(self):
        super().open(PROFILE_URL)

    @allure.step('Кликнуть "История заказов"')
    def click_order_history(self):
        self.click(ProfilePageLocators.ORDER_HISTORY_LINK)

    @allure.step('Кликнуть "Выход"')
    def click_logout(self):
        self.click(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step('Получить номер первого заказа из истории')
    def get_first_order_number(self):
        """
        Таймаут 20с — страница order-history грузит заказы через API,
        и только что созданный заказ может появиться не сразу.
        """
        text = self.wait_for_element(
            ProfilePageLocators.FIRST_ORDER_NUMBER, timeout=20
        ).text
        return text.replace('#', '').strip()
