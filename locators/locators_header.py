from selenium.webdriver.common.by import By


class HeaderLocators:
    # Навигация — клик по ссылке через href, надёжнее чем по тексту
    CONSTRUCTOR_LINK = (By.XPATH, "//a[@href='/']")
    ORDER_FEED_LINK = (By.XPATH, "//a[@href='/feed']")
    PROFILE_LINK = (By.XPATH, "//a[@href='/account']")
