from selenium.webdriver.common.by import By


class OrderFeedLocators:
    # Лента заказов — ul.OrderFeed_list__OLh59
    FEED_ORDERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list__')]//li")
    FIRST_ORDER = (By.XPATH, "(//ul[contains(@class, 'OrderFeed_list__')]//li)[1]")

    # Модальное окно деталей заказа
    ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal__')]")
    MODAL_CLOSE = (By.XPATH,
        "//section[contains(@class, 'Modal_modal__')]"
        "//button[contains(@class, 'Modal_modal__close__')]")

    # Счётчики — <p class="OrderFeed_number__2MbrQ text text_type_digits-large">
    ALL_TIME_COUNTER = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__')])[1]")
    TODAY_COUNTER = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__')])[2]")

    # "В работе:" — текст метки, за ним ul.OrderFeed_orderList__cBvyi (без класса Ready)
    # <p>Готовы:</p><p>В работе:</p><ul class="OrderFeed_orderList__cBvyi">
    IN_WORK_SECTION = (By.XPATH,
        "//p[text()='В работе:']/following-sibling::ul[1]")
