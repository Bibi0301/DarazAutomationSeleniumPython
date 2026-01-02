from concurrent.interpreters import create

from pages.login_page import LoginPage
from pages.search_pages import SearchPage


class test_search:
    def setup_method(self):
        self.driver = create_driver()
        self.search_page = SearchPage(self.driver)
        self.driver.get("http://localhost/litecart/")

    def teardown_method(self):
        self.driver.quit()


@pytest.mark.parametrize("search_data", search_data)
def test_search_product(self, search_data):


    try:
        self.login_page.login("dipisha567@gmail.com", "bibisha1213")
        self.search_page.search_product(search_data["product_name"])


    expect Exception as e
