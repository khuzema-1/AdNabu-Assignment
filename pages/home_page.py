from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class HomePage(BasePage):
    SEARCH_TOGGLE = (By.CSS_SELECTOR, "summary[aria-label='Search']")
    SEARCH_INPUT = (By.ID, "Search-In-Modal")
    PREDICTIVE_PRODUCT_LINKS = (By.CSS_SELECTOR, "#predictive-search-results-products-list li a")

    def search(self, term):
        self.click(self.SEARCH_TOGGLE)
        self.wait.until(EC.visibility_of_element_located(self.SEARCH_INPUT))
        self.type_text(self.SEARCH_INPUT, term)
        self.wait.until(EC.presence_of_element_located(self.PREDICTIVE_PRODUCT_LINKS))
        links = self.driver.find_elements(*self.PREDICTIVE_PRODUCT_LINKS)
        return [el.get_attribute("href") for el in links if el.get_attribute("href")]
