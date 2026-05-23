import allure

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from data.urls import BASE_URL, FEED_URL


class TestMainFunctionality:

    @allure.title('Переход в "Конструктор" по клику на ссылку в шапке')
    @allure.description('Со страницы "Лента заказов" клик на "Конструктор" возвращает на главную страницу')
    def test_navigate_to_constructor(self, driver):
        # Начинаем со страницы ленты заказов
        feed_page = OrderFeedPage(driver)
        feed_page.open()
        feed_page.click_constructor()
        feed_page.wait_for_url_contains(BASE_URL)

        # Проверяем, что вернулись на главную (не на /feed)
        assert driver.current_url.rstrip('/') == BASE_URL.rstrip('/')

    @allure.title('Переход в "Лента заказов" по клику на ссылку в шапке')
    @allure.description('С главной страницы клик на "Лента заказов" переходит на /feed')
    def test_navigate_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_order_feed()
        main_page.wait_for_url_contains('/feed')

        assert FEED_URL in driver.current_url

    @allure.title('Клик на ингредиент открывает всплывающее окно с деталями')
    @allure.description('Модальное окно с информацией об ингредиенте появляется после клика на карточку')
    def test_ingredient_popup_opens(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_first_ingredient()

        assert main_page.is_modal_open()

    @allure.title('Всплывающее окно закрывается кликом по крестику')
    @allure.description('Модальное окно с деталями ингредиента закрывается при нажатии на кнопку закрытия')
    def test_ingredient_popup_closes_on_cross_click(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_first_ingredient()
        # Убеждаемся, что модалка открылась
        main_page.is_modal_open()
        main_page.close_modal()

        assert main_page.is_modal_closed()

    @allure.title('При добавлении ингредиента в заказ увеличивается счётчик ингредиента')
    @allure.description('Счётчик на карточке ингредиента становится больше нуля после перетаскивания в конструктор')
    def test_ingredient_counter_increases_when_added(self, driver):
        main_page = MainPage(driver)
        main_page.open()

        counter_before = main_page.get_first_sauce_counter()
        main_page.add_sauce_to_constructor()

        counter_after = main_page.get_first_sauce_counter()
        assert counter_after > counter_before

    @allure.title('Залогиненный пользователь может оформить заказ')
    @allure.description('После добавления ингредиентов и нажатия "Оформить заказ" появляется окно с номером заказа')
    def test_logged_in_user_can_place_order(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        main_page.open()
        main_page.add_bun_to_constructor()
        main_page.click_submit_order()

        # Ждём появления номера заказа (может занять до 30 секунд)
        order_number = main_page.get_order_number_from_modal()

        assert order_number.isdigit()
