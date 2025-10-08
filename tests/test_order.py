import pytest
from selenium import webdriver
from pages.main_page import MainPage
from pages.order_page import OrderPage

TEST_DATA = [
    ("Иван", "Петров", "Москва, Ленина 10", "Арбатская", "+79991234567", "01.12.2024", "Комментарий 1"),
    ("Ольга", "Сидорова", "Санкт-Петербург, Невский пр. 20", "Невский", "+79991234568", "05.12.2024", "Комментарий 2")
]

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Firefox()
    driver.get("https://qa-scooter.praktikum-services.ru/")
    yield driver
    driver.quit()

@pytest.mark.parametrize("first,last,address,metro,phone,date,comment", TEST_DATA)
def test_order_flow(driver, first, last, address, metro, phone, date, comment):
    main = MainPage(driver)
    main.click_order_button_top()

    order_page = OrderPage(driver)
    order_page.fill_personal_info(first, last, address, metro, phone)
    order_page.fill_scooter_details(date, comment)
    order_page.submit_order()

    assert "Заказ оформлен" in order_page.get_success_message()