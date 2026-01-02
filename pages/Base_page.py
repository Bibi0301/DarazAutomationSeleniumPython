from selenium.common import TimeoutException
from selenium.webdriver.chrome.webdriver import
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver =driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
      return self.wait.until(EC.presence_of_element_locater(locator))

    def find_clickable_element(self, locater):
        return self.wait.until(EC.element_to_be_clickable(locater))

    def find_visible_element(self, locater):
        return self.wait.until(EC.visibility_of_element_located(locater))

    def enter_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def click_element(self, locator):
        element = self.find_clickable_element(locator)
        element.click()

    def get_text(self, locator):
        element = self.find_element(locator)
        return element.text

    def is_element_present(self, locator):
        try:
            self.find_element(locator)
            return True
        except TimeoutException:
            return False