import allure
import pytest
from data import ORDERS
from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature('Заказ самоката')
class TestOrder:
    @pytest.mark.parametrize('entry, order', [('top', ORDERS[0]), ('bottom', ORDERS[1])],
                             ids=['top-order', 'bottom-order'])
    @allure.title('Успешное оформление заказа через кнопку {entry}')
    def test_successful_order(self, driver, entry, order):
        main = MainPage(driver)
        main.open()
        main.start_order(entry)
        page = OrderPage(driver)
        page.fill_customer(order)
        page.fill_rental(order)
        page.confirm()
        assert 'Заказ оформлен' in page.success_message()
