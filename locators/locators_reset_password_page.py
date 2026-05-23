from selenium.webdriver.common.by import By


class ResetPasswordLocators:
    # Поле пароля — имеет name="Введите новый пароль" (из реального HTML)
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")

    # Иконка глаза — div.input__icon-action (из реального HTML)
    SHOW_HIDE_BUTTON = (By.XPATH, "//div[contains(@class, 'input__icon-action')]")
