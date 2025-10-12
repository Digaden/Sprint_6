from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def find_element(self, locator):
        return self.wait_for_element(locator)

    def click_element(self, locator):
        element = self.find_element(locator)
        element.click()

    def send_keys_to_element(self, locator, keys):
        element = self.find_element(locator)
        element.send_keys(keys)

    def get_element_text(self, locator):
        element = self.find_element(locator)
        return element.text