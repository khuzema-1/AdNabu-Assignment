from selenium.webdriver.common.by import By
from .base_page import BasePage


class PasswordPage(BasePage):
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def unlock(self, password):
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)
