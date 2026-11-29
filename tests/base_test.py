import threading

import allure
import pytest
from selenium import webdriver

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def create_driver(settings):
    options = webdriver.ChromeOptions()
    if settings.headless:
        options.add_argument("--headless=new")
    options.add_argument(f"--window-size={settings.window_size}")
    # Встроенный DNS-клиент Chrome на рабочем компьютере часто давал ERR_SOCKET_NOT_CONNECTED,
    # а окно Chrome об утечке пароля после входа перехватывает клики Selenium.
    options.add_argument("--disable-features=AsyncDns,PasswordLeakDetection")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    return webdriver.Chrome(options=options)


class BaseTest:
    # Аналог ThreadLocal<WebDriver>: каждый поток видит только свой драйвер
    _local = threading.local()

    @property
    def driver(self):
        return self._local.driver

    @pytest.fixture(autouse=True)
    def browser(self, request, settings):
        """До теста — аналог @BeforeMethod, после yield — аналог @AfterMethod."""
        self.settings = settings
        self._local.driver = create_driver(settings)
        yield
        try:
            report = getattr(request.node, "rep_call", None)
            if report is not None and report.failed:
                self.save_screenshot(request.node.name)
        finally:
            # Браузер закрывается, даже если скриншот снять не удалось
            self._local.driver.quit()

    def save_screenshot(self, test_name):
        path = self.settings.screenshots_dir / f"{test_name}.png"
        self.driver.save_screenshot(str(path))
        allure.attach.file(str(path), name="Скриншот при падении",
                           attachment_type=allure.attachment_type.PNG)

    def open_login_page(self, timeout=None):
        page = LoginPage(self.driver, timeout or self.settings.timeout)
        return page.open(self.settings.base_url)

    def log_in(self, username="standard_user"):
        self.open_login_page().log_in(username, self.settings.password)
        return InventoryPage(self.driver, self.settings.timeout).wait_loaded()
