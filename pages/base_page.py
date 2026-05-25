import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException

from locators.locators_header import HeaderLocators


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открыть страницу: {url}')
    def open(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Дождаться видимости элемента')
    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Дождаться кликабельности элемента')
    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step('Кликнуть по элементу')
    def click(self, locator):
        element = self.wait_for_clickable(locator)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script('arguments[0].click()', element)

    @allure.step('Ввести текст в поле')
    def fill(self, locator, text):
        self.wait_for_element(locator).send_keys(text)

    @allure.step('Получить текст элемента')
    def get_text(self, locator):
        return self.wait_for_element(locator).text

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Дождаться URL содержащего "{url_part}"')
    def wait_for_url_contains(self, url_part, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(url_part))

    def is_element_present(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    @allure.step('Дождаться исчезновения элемента')
    def wait_for_invisibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script('arguments[0].scrollIntoView();', element)

    @allure.step('Проверить, находится ли элемент в фокусе')
    def is_element_focused(self, locator):
        """
        Проверяет, является ли элемент текущим document.activeElement.
        Используется в reset_password_page для проверки активности поля пароля.
        """
        element = self.find_element(locator)
        return self.driver.execute_script(
            'return document.activeElement === arguments[0]', element
        )

    @allure.step('Установить значение в localStorage')
    def set_local_storage(self, key, value):
        """Устанавливает значение в localStorage браузера."""
        self.driver.execute_script(
            'localStorage.setItem(arguments[0], arguments[1])', key, value
        )

    @allure.step('Перезагрузить страницу')
    def refresh_page(self):
        """Перезагружает текущую страницу."""
        self.driver.refresh()

    @allure.step('Закрыть баннер если он открыт и виден')
    def close_modal_if_present(self, timeout=2):
        """
        Закрывает баннер «Войти в аккаунт» если он ВИДИМ.
        Локатор хранится в HeaderLocators.BANNER_CLOSE_BUTTON.
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(HeaderLocators.BANNER_CLOSE_BUTTON)
            )
            self.driver.execute_script('arguments[0].click()', element)
            WebDriverWait(self.driver, 3).until(
                EC.invisibility_of_element_located(HeaderLocators.BANNER_CLOSE_BUTTON)
            )
        except Exception:
            pass

    @allure.step('Перетащить ингредиент в конструктор (drag-and-drop)')
    def drag_and_drop(self, source_locator, target_locator):
        """JS-симуляция drag-and-drop для React DnD (HTML5 backend)."""
        source = self.wait_for_element(source_locator)
        target = self.wait_for_element(target_locator)

        self.driver.execute_script("""
            var src = arguments[0];
            var tgt = arguments[1];

            var dt = {
                data: {}, types: [], files: [],
                setData: function(type, val) { this.data[type] = val; this.types.push(type); },
                getData: function(type) { return this.data[type] || ''; },
                clearData: function() { this.data = {}; this.types = []; },
                effectAllowed: 'all',
                dropEffect: 'move'
            };

            function fireEvent(node, type, coords) {
                var evt;
                try {
                    evt = new DragEvent(type, {
                        bubbles: true, cancelable: true,
                        clientX: coords.x, clientY: coords.y,
                        dataTransfer: dt
                    });
                } catch(e) {
                    evt = document.createEvent('Event');
                    evt.initEvent(type, true, true);
                    evt.dataTransfer = dt;
                }
                node.dispatchEvent(evt);
            }

            var srcR = src.getBoundingClientRect();
            var tgtR = tgt.getBoundingClientRect();
            var sC = { x: srcR.left + srcR.width/2,  y: srcR.top + srcR.height/2 };
            var tC = { x: tgtR.left + tgtR.width/2,  y: tgtR.top + tgtR.height/2 };

            fireEvent(src, 'mousedown',  sC);
            fireEvent(src, 'dragstart',  sC);
            fireEvent(src, 'drag',       sC);
            fireEvent(tgt, 'dragenter',  tC);
            fireEvent(tgt, 'dragover',   tC);
            fireEvent(tgt, 'drop',       tC);
            fireEvent(src, 'dragend',    sC);
        """, source, target)

        WebDriverWait(self.driver, 3).until(
            EC.visibility_of_element_located(target_locator)
        )

    # --- Навигация в шапке ---

    @allure.step('Кликнуть "Конструктор" в шапке')
    def click_constructor(self):
        self.click(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step('Кликнуть "Лента Заказов" в шапке')
    def click_order_feed(self):
        self.click(HeaderLocators.ORDER_FEED_LINK)

    @allure.step('Кликнуть "Личный Кабинет" в шапке')
    def click_profile(self):
        self.click(HeaderLocators.PROFILE_LINK)
