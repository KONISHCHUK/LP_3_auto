from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def item_names(self):
        self.visible(self.CART_ITEM)
        return [element.text for element in self.find_all(self.ITEM_NAME)]

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
