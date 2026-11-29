import pytest

from data.products import BACKPACK_ID, BACKPACK_NAME, PRODUCTS_COUNT
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from tests.base_test import BaseTest


class TestShop(BaseTest):

    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.order(1)
    def test_login(self):
        self.log_in()
        assert self.driver.current_url.endswith("/inventory.html")

    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.order(2)
    def test_add_to_cart(self):
        inventory = self.log_in()
        inventory.add_to_cart(BACKPACK_ID)
        assert inventory.cart_count() == 1
        inventory.open_cart()
        assert CartPage(self.driver, self.settings.timeout).item_names() == [BACKPACK_NAME]

    @pytest.mark.regression
    @pytest.mark.order(3)
    def test_remove_from_cart(self):
        inventory = self.log_in()
        inventory.add_to_cart(BACKPACK_ID)
        inventory.remove_from_cart(BACKPACK_ID)
        assert inventory.cart_count() == 0

    @pytest.mark.regression
    @pytest.mark.order(4)
    def test_sort_by_price_high_to_low(self):
        inventory = self.log_in()
        inventory.sort_by("hilo")
        prices = inventory.prices()
        assert len(prices) == PRODUCTS_COUNT
        assert prices == sorted(prices, reverse=True)

    @pytest.mark.regression
    @pytest.mark.order(5)
    def test_logout(self):
        self.log_in().log_out()
        assert LoginPage(self.driver, self.settings.timeout).is_opened()
        assert self.driver.current_url == self.settings.base_url
