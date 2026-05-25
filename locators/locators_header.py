from selenium.webdriver.common.by import By


class HeaderLocators:
    # Навигация — клик по ссылке через href, надёжнее чем по тексту
    CONSTRUCTOR_LINK = (By.XPATH, "//a[@href='/']")
    ORDER_FEED_LINK = (By.XPATH, "//a[@href='/feed']")
    PROFILE_LINK = (By.XPATH, "//a[@href='/account']")

 # Кнопка закрытия баннера «Войти в аккаунт» (показывается для неавторизованных)
    BANNER_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")