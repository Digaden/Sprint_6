import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import ORDER_TEST_DATA  # Импорт тестовых данных

class TestOrderFlow:
    @pytest.mark.parametrize("first,last,address,metro,phone,date,comment", ORDER_TEST_DATA)
    def test_order_flow(self, driver, first, last, address, metro, phone, date, comment):
        main = MainPage(driver)

        # Проверка перехода по кнопке "Заказать" сверху страницы
        main.click_order_button_top()

        order_page = OrderPage(driver)

        # Заполнение данных заказа и валидация успешного сообщения
        order_page.fill_personal_info(first, last, address, metro, phone)
        order_page.fill_scooter_details(date, comment)
        order_page.submit_order()

        assert "Заказ оформлен" in order_page.get_success_message()

        # Проверка на кнопку "Заказать" снизу страницы
        main.click_order_button_bottom()

        # Проверка, что мы все еще на странице заказа
        order_page.fill_personal_info(first, last, address, metro, phone)
        order_page.fill_scooter_details(date, comment)
        order_page.submit_order()

        assert "Заказ оформлен" in order_page.get_success_message()

    @pytest.mark.parametrize("first,last,address,metro,phone,date,comment", ORDER_TEST_DATA)
    def test_navigation_to_main_page(self, driver, first, last, address, metro, phone, date, comment):
        main = MainPage(driver)
        main.click_order_button_top()

        order_page = OrderPage(driver)
        order_page.fill_personal_info(first, last, address, metro, phone)
        order_page.fill_scooter_details(date, comment)
        order_page.submit_order()

        assert "Заказ оформлен" in order_page.get_success_message()

        # Возврат на главную страницу
        driver.back()
        assert "Скейт" in driver.title  # Проверка заголовка главной страницы