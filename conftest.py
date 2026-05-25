import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from data.helpers import generate_user_data
from data.api_client import register_user, login_user, delete_user
from data.urls import BASE_URL
from pages.base_page import BasePage


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    """
    Фикстура создания драйвера браузера.
    params=['chrome', 'firefox'] — каждый тест запускается в обоих браузерах.
    """
    browser = request.param

    if browser == 'chrome':
        options = ChromeOptions()
        options.add_argument('--start-maximized')
        d = webdriver.Chrome(options=options)
    else:
        options = FirefoxOptions()
        options.add_argument('--start-maximized')
        d = webdriver.Firefox(options=options)

    yield d
    d.quit()


@pytest.fixture
def user():
    """Создаёт тестового пользователя через API перед тестом и удаляет после."""
    data = generate_user_data()
    register_user(data)

    yield data

    login_resp = login_user(data['email'], data['password'])
    if login_resp.status_code == 200:
        token = login_resp.json().get('accessToken')
        if token:
            delete_user(token)


@pytest.fixture
def logged_in_driver(driver, user):
    """
    Авторизует пользователя через API и прописывает токены в localStorage.
    Все обращения к браузеру делегированы методам BasePage —
    прямых вызовов driver здесь нет.
    Возвращает driver (не yield), т.к. teardown не нужен —
    пользователь удаляется в фикстуре user, браузер закрывается в фикстуре driver.
    """
    login_resp = login_user(user['email'], user['password'])
    access_token = login_resp.json().get('accessToken')
    refresh_token = login_resp.json().get('refreshToken')

    page = BasePage(driver)
    page.open(BASE_URL)
    page.set_local_storage('accessToken', access_token)
    page.set_local_storage('refreshToken', refresh_token)
    page.refresh_page()

    return driver
