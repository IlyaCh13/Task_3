from selenium.webdriver.common.by import By


class OrderFeedLocators:
    # Лента заказов
    FEED_ORDERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list__')]//li")
    FIRST_ORDER = (By.XPATH, "(//ul[contains(@class, 'OrderFeed_list__')]//li)[1]")

    # Модальное окно деталей заказа
    ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal__')]")
    MODAL_CLOSE = (By.XPATH,
        "//section[contains(@class, 'Modal_modal__')]"
        "//button[contains(@class, 'Modal_modal__close__')]")

    # Счётчики
    ALL_TIME_COUNTER = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__')])[1]")
    TODAY_COUNTER = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__')])[2]")

    # Раздел "В работе"
    IN_WORK_SECTION = (By.XPATH,
        "//p[text()='В работе:']/following-sibling::ul[1]")

    # Шаблоны XPath для поиска конкретного заказа по номеру.
    # Используются в page-методах через .format(order_number=...) — так XPath хранится
    # в locators, а page-метод лишь подставляет значение.
    ORDER_IN_WORK_XPATH = (
        "//p[text()='В работе:']/following-sibling::ul[1]"
        "//li[contains(text(), '{order_number}')]"
    )
    ORDER_IN_FEED_XPATH = (
        "//ul[contains(@class, 'OrderFeed_list__')]"
        "//p[contains(text(), '{order_number}')]"
    )
