import pytest

from data.login_data import LoginDataProvider
from data.products import PRODUCTS_COUNT
from pages.inventory_page import InventoryPage
from tests.base_test import BaseTest


@pytest.mark.regression
class TestLoginUsers(BaseTest):

    @pytest.mark.parametrize("case", LoginDataProvider.cases())
    def test_login_with_user(self, case):
        timeout = case.timeout or self.settings.timeout
        login = self.open_login_page(timeout)
        login.log_in(case.username, self.settings.password)

        if case.error:
            assert login.error_text() == case.error
        else:
            images = InventoryPage(self.driver, timeout).wait_loaded().image_sources()
            assert len(images) == PRODUCTS_COUNT
            # У problem_user у всех товаров одна и та же картинка-заглушка
            unique_images = 1 if case.broken_images else PRODUCTS_COUNT
            assert len(set(images)) == unique_images
