from selenium.webdriver.common.by import By
from .base_page import BasePage


class CartPage(BasePage):
    CART_ITEM_NAME = (By.CSS_SELECTOR, "a.cart-item__name")

    def get_item_names(self):
        items = self.driver.find_elements(*self.CART_ITEM_NAME)
        return [item.text.strip() for item in items]

    def contains_product(self, product_name):
        return any(product_name.lower() in name.lower() for name in self.get_item_names())
