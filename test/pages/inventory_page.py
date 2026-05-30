from selenium.webdriver.common.by import By


class InventoryPage:

    ADD_TO_CART = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver

    def add_product_to_cart(self):
        self.driver.find_element(*self.ADD_TO_CART).click()

    def get_cart_count(self):
        return self.driver.find_element(*self.CART_BADGE).text

    def logout(self):
        self.driver.find_element(*self.MENU_BUTTON).click()
        self.driver.find_element(*self.LOGOUT_LINK).click()