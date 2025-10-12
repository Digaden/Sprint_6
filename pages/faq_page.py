from selenium.webdriver.common.by import By
from base_page import BasePage  
import allure

class FAQPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Clicking on question at index {question_index}")
    def click_question(self, question_index):
        locator = (By.ID, f"accordion__heading-{question_index}")
        self.click_element(locator)

    @allure.step("Getting answer text from question at index {question_index}")
    def get_answer_text(self, question_index):
        locator = (By.ID, f"accordion__panel-{question_index}")
        return self.get_element_text(locator)