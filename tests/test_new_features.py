import pytest

from data.products import BACKPACK_ID
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from tests.base_test import BaseTest


@pytest.mark.regression
class TestNewFeatures(BaseTest):

    def test_filter_by_name_z_to_a(self):
        inventory = self.log_in()
        inventory.sort_by("za")
        names = inventory.names()
        assert names == sorted(names, reverse=True)

    def test_checkout(self):
        inventory = self.log_in()
        inventory.add_to_cart(BACKPACK_ID)
        inventory.open_cart()
        CartPage(self.driver, self.settings.timeout).checkout()

        checkout = CheckoutPage(self.driver, self.settings.timeout)
        checkout.fill_info("Ilya", "Konishchuk", "101000")
        assert checkout.total() == "Total: $32.39"
        assert checkout.finish() == "Thank you for your order!"
