from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, '[data-test="error"]')

    def open(self, url):
        self.driver.get(url)
        self.visible(self.USERNAME)
        return self

    def log_in(self, username, password):
        self.find(self.USERNAME).send_keys(username)
        self.find(self.PASSWORD).send_keys(password)
        self.find(self.LOGIN_BUTTON).click()

    def error_text(self):
        return self.visible(self.ERROR).text

    def is_opened(self):
        return self.visible(self.LOGIN_BUTTON).is_displayed()
