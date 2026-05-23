import allure
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage
from locators.locators_main_page import MainPageLocators
from data.urls import BASE_URL


class MainPage(BasePage):

    @allure.step('Открыть главную страницу (конструктор)')
    def open(self):
        super().open(BASE_URL)
        self.close_modal_if_present()

    @allure.step('Кликнуть по первому соусу')
    def click_first_ingredient(self):
        self.click(MainPageLocators.FIRST_SAUCE)

    @allure.step('Закрыть модальное окно крестиком')
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE)

    @allure.step('Проверить, что модальное окно открыто')
    def is_modal_open(self):
        return self.is_element_present(MainPageLocators.MODAL)

    @allure.step('Проверить, что модальное окно закрыто')
    def is_modal_closed(self):
        return self.wait_for_invisibility(MainPageLocators.MODAL)

    @allure.step('Получить значение счётчика первого соуса')
    def get_first_sauce_counter(self):
        if self.is_element_present(MainPageLocators.FIRST_SAUCE_COUNTER, timeout=2):
            text = self.get_text(MainPageLocators.FIRST_SAUCE_COUNTER)
            return int(text) if text.isdigit() else 0
        return 0

    @allure.step('Добавить булку в конструктор')
    def add_bun_to_constructor(self):
        self.drag_and_drop(MainPageLocators.FIRST_BUN, MainPageLocators.BUN_DROP_ZONE)

    @allure.step('Добавить соус в конструктор')
    def add_sauce_to_constructor(self):
        self.drag_and_drop(MainPageLocators.FIRST_SAUCE, MainPageLocators.INGREDIENT_DROP_ZONE)

    @allure.step('Нажать "Оформить заказ"')
    def click_submit_order(self):
        self.click(MainPageLocators.ORDER_SUBMIT_BUTTON)

    @allure.step('Получить реальный номер заказа из модального окна')
    def get_order_number_from_modal(self):
        """
        Ждёт пока h2 в модалке покажет РЕАЛЬНЫЙ номер (не плейсхолдер 9999).
        Заказ обрабатывается асинхронно, поэтому таймаут 30 секунд.
        """
        def is_real_number(driver):
            els = driver.find_elements(*MainPageLocators.ORDER_NUMBER_IN_MODAL)
            if els and els[0].is_displayed():
                text = els[0].text.strip()
                if text.isdigit() and text != '9999':
                    return text
            return False

        return WebDriverWait(self.driver, 30).until(is_real_number)

    @allure.step('Оформить заказ и вернуть его номер')
    def place_order(self):
        self.add_bun_to_constructor()
        self.click_submit_order()
        order_number = self.get_order_number_from_modal()
        self.close_modal()
        return order_number
