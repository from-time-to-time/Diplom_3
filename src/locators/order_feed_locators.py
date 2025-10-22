from selenium.webdriver.common.by import By

class OrderFeedLocators:
    #список заказов
    ORDER_LIST = (By.CSS_SELECTOR, 'ul[class*="OrderFeed_list"]')
    ORDER_ITEM = (By.CSS_SELECTOR, 'ul[class*="OrderFeed_list"] > li')
    ORDER_NUMBER_IN_ITEM = (By.CSS_SELECTOR,'li[class*="OrderHistory_listItem"] div[class*="OrderHistory_textBox"] p.text_type_digits-default')
    #счетчики
    ALL_ORDER_COUNT = (By.XPATH, "(//p[contains(text(), 'Выполнено за все время:')]/following-sibling::p[contains(@class, 'OrderFeed_number')])")
    TODAY_ORDER_COUNT = (By.XPATH, "(//p[contains(text(), 'Выполнено за сегодня:')]/following-sibling::p[contains(@class, 'OrderFeed_number')])")
    #колонка "В работе"
    PREPARING_LIST = (By.XPATH, "(//ul[contains(@class, 'OrderFeed_orderListReady')])")
    PREPARING_ORDER = (By.XPATH, "(//ul[contains(@class, 'OrderFeed_orderListReady')]//li[contains(@class, 'text_type_digits-default')])")
    #модалка заказа
    MODAL = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] div[class*='Modal_modal__container']")
    ORDER_NUMBER = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] div[class*='Modal_orderBox'] > p[class*='text_type_digits']")
    TITLE = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] h2")
    COMPOSE_TITLE = (By.XPATH, "(//p[contains(@class, 'text') and contains(text(), 'Cостав')])")
    COMPOSE_LIST = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] ul[class*='Modal_list']")
    FINAL_PRICE = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] div[class*='Modal_priceContainer'] div[class*='Modal_priceBox']")
    TIME = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] p[class*='text_color_inactive']")
    CLOSE_BUTTON = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] button[class*='Modal_modal__close']")