from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def wait_until_element_clickable(self, locator):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))

    def wait_until_visible(self, locator):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))

    def click_element(self, locator):
        self.wait_until_element_clickable(locator)
        element = self.driver.find_element(*locator)
        element.click()

    def get_element_text(self, locator):
        self.wait_until_visible(locator)
        element = self.driver.find_element(*locator)
        return element.text