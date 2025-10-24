from selenium.webdriver.common.by import By

class BasePageLocators:
    PERSONAL_AREA_ICON = (By.CSS_SELECTOR, 'a[href="/account"]')
    CONSTRUCTOR_ICON = (By.CSS_SELECTOR, 'a[aria-current="page"][class*="AppHeader_header"]')
    ORDER_FEED_ICON = (By.CSS_SELECTOR, 'a[href="/feed"]')
