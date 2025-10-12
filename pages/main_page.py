from selenium.webdriver.common.by import By
from base_page import BasePage  
import allure

class MainPage(BasePage):  # Изменено для наследования от BasePage
    def __init__(self, driver):
        super().__init__(driver)

    ORDER_BUTTON_TOP = (By.XPATH, "(//button[contains(@class, 'Button_Button__ra12g')])[1]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[contains(@class, 'Button_Button__ra12g')])[last()]")
    LOGO_SCOOTER = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter__3lsAR')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex__3TSOI')]")

    @allure.step("Clicking the top order button")
    def click_order_button_top(self):
        self.click_element(self.ORDER_BUTTON_TOP)

    @allure.step("Clicking the bottom order button")
    def click_order_button_bottom(self):
        self.click_element(self.ORDER_BUTTON_BOTTOM)

    @allure.step("Clicking the scooter logo")
    def click_logo_scooter(self):
        self.click_element(self.LOGO_SCOOTER)

    @allure.step("Clicking Yandex logo")
    def click_logo_yandex(self):
        self.click_element(self.LOGO_YANDEX)