import pytest
import config
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


class TestSearchAndAddToCart:
    def test_search_product_and_add_to_cart(self, driver):
        home = HomePage(driver)
        product_urls = home.search(config.SEARCH_TERM)

        product = ProductPage(driver)
        available_url = None
        for url in product_urls:
            driver.get(url)
            if product.is_in_stock():
                available_url = url
                break

        if not available_url:
            pytest.skip(f"All '{config.SEARCH_TERM}' products are currently sold out")

        product_name = product.get_product_name()
        product.add_to_cart()

        cart = CartPage(driver)
        assert cart.contains_product(product_name), \
            f"'{product_name}' not found in cart. Cart has: {cart.get_item_names()}"
