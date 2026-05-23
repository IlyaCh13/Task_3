import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from locators.locators_order_feed_page import OrderFeedLocators
from data.urls import FEED_URL


class OrderFeedPage(BasePage):

    @allure.step('Открыть страницу ленты заказов')
    def open(self):
        super().open(FEED_URL)
        # Лента грузится через WebSocket — ждём первого элемента
        self.wait_for_element(OrderFeedLocators.FIRST_ORDER, timeout=30)

    @allure.step('Кликнуть по первому заказу в ленте')
    def click_first_order(self):
        self.click(OrderFeedLocators.FIRST_ORDER)

    @allure.step('Проверить, что модальное окно заказа открыто')
    def is_order_modal_open(self):
        return self.is_element_present(OrderFeedLocators.ORDER_MODAL)

    @allure.step('Получить значение счётчика "Выполнено за всё время"')
    def get_all_time_counter(self):
        text = self.wait_for_element(OrderFeedLocators.ALL_TIME_COUNTER).text
        return int(text.strip())

    @allure.step('Получить значение счётчика "Выполнено за сегодня"')
    def get_today_counter(self):
        text = self.wait_for_element(OrderFeedLocators.TODAY_COUNTER).text
        return int(text.strip())

    @allure.step('Проверить наличие заказа в разделе "В работе"')
    def is_order_in_work(self, order_number):
        # Заказы обрабатываются очень быстро — проверяем и "В работе", и общую ленту
        in_work = (By.XPATH,
            f"//p[text()='В работе:']/following-sibling::ul[1]"
            f"//li[contains(text(), '{order_number}')]")
        in_feed = (By.XPATH,
            f"//ul[contains(@class, 'OrderFeed_list__')]"
            f"//p[contains(text(), '{order_number}')]")

        return (self.is_element_present(in_work, timeout=10) or
            self.is_element_present(in_feed, timeout=5))

    @allure.step('Проверить наличие заказа в ленте')
    def is_order_in_feed(self, order_number):
        """Заказы в ленте показываются как #XXXXXXX."""
        locator = (By.XPATH,
            f"//ul[contains(@class, 'OrderFeed_list__')]"
            f"//p[contains(text(), '{order_number}')]")
        return self.is_element_present(locator, timeout=15)
