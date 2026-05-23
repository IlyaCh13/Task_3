from selenium.webdriver.common.by import By


class ProfilePageLocators:
    ORDER_HISTORY_LINK = (By.XPATH, "//a[@href='/account/order-history']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

    # Реальный класс из HTML: "text text_type_digits-default" + текст начинается с #
    FIRST_ORDER_NUMBER = (By.XPATH,
        "(//p[contains(@class, 'text_type_digits-default') and starts-with(text(), '#')])[1]")
