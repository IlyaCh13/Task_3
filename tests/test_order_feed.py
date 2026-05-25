import allure

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.profile_page import ProfilePage


class TestOrderFeed:

    @allure.title('Клик на заказ в ленте открывает всплывающее окно с деталями')
    def test_order_popup_opens_on_click(self, driver):
        feed_page = OrderFeedPage(driver)
        feed_page.open()
        feed_page.click_first_order()

        assert feed_page.is_order_modal_open()

    @allure.title('Заказы пользователя из "История заказов" отображаются в "Лента заказов"')
    def test_user_orders_appear_in_feed(self, logged_in_driver):
        # Оформляем заказ через UI
        main_page = MainPage(logged_in_driver)
        main_page.open()
        order_number = main_page.place_order()

        # Переходим в профиль через UI (прямой URL /account/order-history не открывается напрямую)
        profile_page = ProfilePage(logged_in_driver)
        profile_page.open()
        profile_page.click_order_history()
        profile_page.wait_for_url_contains('order-history')
        history_order_number = profile_page.get_first_order_number()

        # Проверяем что заказ виден в ленте
        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open()

        assert feed_page.is_order_in_feed(history_order_number)

    @allure.title('При создании нового заказа счётчик "Выполнено за всё время" увеличивается')
    def test_all_time_counter_increases_after_new_order(self, logged_in_driver):
        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open()
        counter_before = feed_page.get_all_time_counter()

        main_page = MainPage(logged_in_driver)
        main_page.open()
        main_page.place_order()

        feed_page.open()
        counter_after = feed_page.get_all_time_counter()

        assert counter_after > counter_before

    @allure.title('При создании нового заказа счётчик "Выполнено за сегодня" увеличивается')
    def test_today_counter_increases_after_new_order(self, logged_in_driver):
        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open()
        counter_before = feed_page.get_today_counter()

        main_page = MainPage(logged_in_driver)
        main_page.open()
        main_page.place_order()

        feed_page.open()
        counter_after = feed_page.get_today_counter()

        assert counter_after > counter_before

    @allure.title('После оформления заказа его номер появляется в разделе "В работе"')
    def test_new_order_appears_in_work_section(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        main_page.open()
        main_page.add_bun_to_constructor()
        main_page.click_submit_order()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_modal()

        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open()

        assert feed_page.is_order_in_work(order_number)
