import pytest

from data.login_data import LoginDataProvider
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
            unique_images = 1 if case.broken_images else len(images)
            assert len(set(images)) == unique_images
