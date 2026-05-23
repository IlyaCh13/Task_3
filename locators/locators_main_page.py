from selenium.webdriver.common.by import By


class MainPageLocators:
    # ─── ИНГРЕДИЕНТЫ ───
    # Карточки ингредиентов — это <a draggable="true">, НЕ <li>!
    # Класс: BurgerIngredient_ingredient__1TVf6
    FIRST_BUN = (By.XPATH,
        "(//h2[text()='Булки']/following::a[@draggable='true'])[1]")
    FIRST_SAUCE = (By.XPATH,
        "(//h2[text()='Соусы']/following::a[@draggable='true'])[1]")

    # Счётчик на карточке (class: counter_counter__num__*)
    FIRST_SAUCE_COUNTER = (By.XPATH,
        "(//h2[text()='Соусы']/following::a[@draggable='true'])[1]"
        "//p[contains(@class, 'counter_counter__num__')]")

    # ─── КОНСТРУКТОР (drop-target) ───
    # <section class="BurgerConstructor_basket__29Cd7 mt-25 ">
    BUN_DROP_ZONE = (By.XPATH,
        "//section[contains(@class, 'BurgerConstructor_basket__')]")
    INGREDIENT_DROP_ZONE = (By.XPATH,
        "//section[contains(@class, 'BurgerConstructor_basket__')]")

    # ─── ОФОРМЛЕНИЕ ЗАКАЗА ───
    ORDER_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    # ─── МОДАЛЬНОЕ ОКНО ───
    # <section class="Modal_modal__P3_V5">
    MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal__')]")

    # Крестик внутри модальной секции — не баннерный крестик снаружи
    # class="Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK"
    MODAL_CLOSE = (By.XPATH,
        "//section[contains(@class, 'Modal_modal__')]"
        "//button[contains(@class, 'Modal_modal__close__')]")

    # Номер заказа — h2 с class Modal_modal__title__*
    # <h2 class="Modal_modal__title_shadow__* Modal_modal__title__* text_type_digits-large">
    ORDER_NUMBER_IN_MODAL = (By.XPATH,
        "//section[contains(@class, 'Modal_modal__')]"
        "//h2[contains(@class, 'Modal_modal__title__')]")
