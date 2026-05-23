import allure

from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from data.urls import PROFILE_URL, ORDER_HISTORY_URL, LOGIN_URL


class TestPersonalAccount:

    @allure.title('Переход в "Личный кабинет" по клику на ссылку в шапке')
    @allure.description('Авторизованный пользователь переходит на /account после клика')
    def test_navigate_to_profile(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        main_page.open()
        main_page.click_profile()
        main_page.wait_for_url_contains('/account')

        assert PROFILE_URL in logged_in_driver.current_url

    @allure.title('Переход в раздел "История заказов"')
    @allure.description('Из профиля можно перейти в историю заказов')
    def test_navigate_to_order_history(self, logged_in_driver):
        profile_page = ProfilePage(logged_in_driver)
        profile_page.open()
        profile_page.click_order_history()
        # URL: /account/order-history (из реального HTML)
        profile_page.wait_for_url_contains('order-history')

        assert 'order-history' in logged_in_driver.current_url

    @allure.title('Выход из аккаунта')
    @allure.description('После нажатия "Выход" переходит на страницу входа')
    def test_logout(self, logged_in_driver):
        profile_page = ProfilePage(logged_in_driver)
        profile_page.open()
        profile_page.click_logout()
        profile_page.wait_for_url_contains('/login')

        assert LOGIN_URL in logged_in_driver.current_url
