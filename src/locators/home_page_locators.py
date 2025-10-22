from selenium.webdriver.common.by import By

class HomePageLocators:
    CONSTRUCTOR_DROP_ZONE = (By.CSS_SELECTOR, "section[class*='BurgerConstructor_basket']")
    BUN = (By.XPATH, "(//h2[contains(text(), 'Булки')]/following-sibling::ul[1][contains(@class, 'BurgerIngredients')])//a")
    SAUCE = (By.XPATH, "(//h2[contains(text(), 'Соусы')]/following-sibling::ul[1][contains(@class, 'BurgerIngredients')])//a")
    FILLING = (By.XPATH, "(//h2[contains(text(), 'Начинки')]/following-sibling::ul[1][contains(@class, 'BurgerIngredients')])//a")
    ING_MODAL = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] div[class*='Modal_modal__container']")
    ING_MODAL_HEADER = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] h2")
    ING_MODAL_PICTURE = (By.CSS_SELECTOR, "img[class*='modal__ingImage']")
    ING_NAME = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened']  p[class*='text_type_main-medium']")
    NUTRIENTS =  (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] ul[class*='Modal_modal__statsList']")
    X_BUTTON = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] button[class*='Modal_modal__close']")

    COUNTER = (By.XPATH, "(.//p[contains(@class, 'counter_counter__num')])")
    LOGIN_BUTTON = (By.XPATH, "(//button[contains(@class, 'button') and contains(text(), 'Войти в аккаунт')])")
    ORDER_BUTTON = (By.XPATH, "(//button[contains(@class, 'button') and contains(text(), 'Оформить заказ')])")

    ORDER_LOADER = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] div[class*='Modal_modal_overlay']")
    ORDER_MODAL = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] div[class*='Modal_modal__contentBox']")
    ORDER_NUMBER = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] h2")
    ORDER_CLOSE_BUTTON = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] button")
