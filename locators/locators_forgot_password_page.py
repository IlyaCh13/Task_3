from selenium.webdriver.common.by import By


class ForgotPasswordLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='text']")
    RESTORE_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
