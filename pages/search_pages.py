from selenium.webdriver.common.by import By
from pages.Base_page import BasePage
class SearchPage(BasePage):
    SEARCH_INPUT = (By.XPATH, "//input[@placeholder='Search in daraz']")
    SEARCH_BUTTON = (By.XPATH, "//a[normalize='submit']")
    def __init__(self, driver):
        super().__init__(driver)

    def search_product(self, product_name):
        self.enter_text(self.SEARCH_INPUT, product_name)

    def click_search_button(self):
        self.click_element(self.SEARCH_BUTTON)

    def validate_search_results(self, expected_product):
        page_text = self.driver.page_source.lower()
        return expected_product.lower() in page_text