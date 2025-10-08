from selenium.webdriver.common.by import By

class FAQPage:
    def __init__(self, driver):
        self.driver = driver

    def click_question(self, question_index):
        locator = (By.ID, f"accordion__heading-{question_index}")
        self.driver.find_element(*locator).click()

    def get_answer_text(self, question_index):
        locator = (By.ID, f"accordion__panel-{question_index}")
        return self.driver.find_element(*locator).text