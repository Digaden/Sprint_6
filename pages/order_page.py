from selenium.webdriver.common.by import By
from base_page import BasePage  
import allure

class OrderPage(BasePage):  # Изменено для наследования от BasePage
    def __init__(self, driver):
        super().__init__(driver)

    FIRST_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_OPTION = (By.XPATH, "//li[@class='select-search__option']")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    DELIVERY_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    DATE_PICKER_DAY = (By.XPATH, "//div[contains(@class, 'react-datepicker__day--') and not(contains(@class, 'outside-month'))]")
    RENTAL_PERIOD = (By.CLASS_NAME, "Dropdown-placeholder")
    PERIOD_OPTION = (By.XPATH, "//div[@class='Dropdown-menu']//div[text()='сутки']")
    COLOR_BLACK = (By.ID, "black")
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_SUBMIT = (By.XPATH, "//button[text()='Заказать']")
    CONFIRM_YES = (By.XPATH, "//button[text()='Да']")
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(text(), 'Заказ оформлен')]")

    @allure.step("Filling personal information")
    def fill_personal_info(self, first_name, last_name, address, metro_station, phone):
        self.driver.find_element(*self.FIRST_NAME).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.ADDRESS).send_keys(address)
        self.driver.find_element(*self.METRO).send_keys(metro_station)
        self.driver.find_element(*self.METRO_OPTION).click()
        self.driver.find_element(*self.PHONE).send_keys(phone)
        self.driver.find_element(*self.NEXT_BUTTON).click()

    @allure.step("Filling scooter details")
    def fill_scooter_details(self, delivery_date, comment):
        self.driver.find_element(*self.DELIVERY_DATE).send_keys(delivery_date)
        self.driver.find_element(*self.DATE_PICKER_DAY).click()
        self.driver.find_element(*self.RENTAL_PERIOD).click()
        self.driver.find_element(*self.PERIOD_OPTION).click()
        self.driver.find_element(*self.COLOR_BLACK).click()
        self.driver.find_element(*self.COMMENT).send_keys(comment)

    @allure.step("Submitting the order")
    def submit_order(self):
        self.driver.find_element(*self.ORDER_SUBMIT).click()
        self.driver.find_element(*self.CONFIRM_YES).click()

    @allure.step("Getting the success message")
    def get_success_message(self):
        return self.get_element_text(self.SUCCESS_MESSAGE)