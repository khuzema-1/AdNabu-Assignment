from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class ProductPage(BasePage):
    PRODUCT_TITLE = (By.CSS_SELECTOR, ".product__title h1")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "button[name='add']")
    CART_DRAWER = (By.CSS_SELECTOR, ".drawer__inner[aria-label='Your cart']")

    def is_in_stock(self):
        return self.find(self.ADD_TO_CART_BTN).is_enabled()

    def get_product_name(self):
        return self.get_text(self.PRODUCT_TITLE).strip()

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BTN)
        self.wait.until(EC.visibility_of_element_located(self.CART_DRAWER))
