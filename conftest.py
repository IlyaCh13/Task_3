import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from data.helpers import generate_user_data
from data.api_client import register_user, login_user, delete_user
from data.urls import BASE_URL


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    """
    Фикстура создания драйвера браузера.
    Параметр params=['chrome', 'firefox'] запускает каждый тест в обоих браузерах автоматически.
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
    """
    Создаёт тестового пользователя через API перед тестом и удаляет его после.
    """
    data = generate_user_data()
    register_user(data)

    yield data

    # Удаляем пользователя после теста
    login_resp = login_user(data['email'], data['password'])
    if login_resp.status_code == 200:
        token = login_resp.json().get('accessToken')
        if token:
            delete_user(token)


@pytest.fixture
def logged_in_driver(driver, user):
    """
    Фикстура для тестов, которым нужен авторизованный пользователь.
    Авторизует пользователя через API (без прохождения UI-формы входа):
    получает токены и прописывает их в localStorage браузера.
    Это быстрее и надёжнее, чем авторизация через UI в каждом тесте.
    """
    login_resp = login_user(user['email'], user['password'])
    access_token = login_resp.json().get('accessToken')
    refresh_token = login_resp.json().get('refreshToken')

    driver.get(BASE_URL)
    driver.execute_script('localStorage.setItem("accessToken", arguments[0])', access_token)
    driver.execute_script('localStorage.setItem("refreshToken", arguments[0])', refresh_token)
    driver.refresh()

    yield driver
