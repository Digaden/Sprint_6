from selenium.webdriver.common.by import By

class MainPage:
    def __init__(self, driver):
        self.driver = driver

    ORDER_BUTTON_TOP = (By.XPATH, "(//button[contains(@class, 'Button_Button__ra12g')])[1]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[contains(@class, 'Button_Button__ra12g')])[last()]")
    LOGO_SCOOTER = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter__3lsAR')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex__3TSOI')]")

    def click_order_button_top(self):
        self.driver.find_element(*self.ORDER_BUTTON_TOP).click()

    def click_order_button_bottom(self):
        self.driver.find_element(*self.ORDER_BUTTON_BOTTOM).click()

    def click_logo_scooter(self):
        self.driver.find_element(*self.LOGO_SCOOTER).click()

    def click_logo_yandex(self):
        self.driver.find_element(*self.LOGO_YANDEX).click()