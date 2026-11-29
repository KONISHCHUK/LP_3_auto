from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    PRODUCT_LIST = (By.CLASS_NAME, "inventory_list")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_IMAGE = (By.CSS_SELECTOR, "img.inventory_item_img")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def wait_loaded(self):
        self.visible(self.PRODUCT_LIST)
        return self

    def add_to_cart(self, product_id):
        self.click((By.ID, f"add-to-cart-{product_id}"))

    def remove_from_cart(self, product_id):
        self.click((By.ID, f"remove-{product_id}"))

    def cart_count(self):
        badges = self.find_all(self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def names(self):
        return [element.text for element in self.find_all(self.PRODUCT_NAME)]

    def prices(self):
        prices = self.find_all(self.PRODUCT_PRICE)
        return [float(element.text.replace("$", "")) for element in prices]

    def image_sources(self):
        return [element.get_attribute("src") for element in self.find_all(self.PRODUCT_IMAGE)]

    def sort_by(self, value):
        Select(self.find(self.SORT_SELECT)).select_by_value(value)
        self.wait.until(lambda _: self.find(self.SORT_SELECT).get_attribute("value") == value)

    def open_cart(self):
        self.click(self.CART_LINK)

    def log_out(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
