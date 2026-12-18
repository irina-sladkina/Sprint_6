from datetime import date, timedelta
import allure
from locators.order_locators import OrderLocators
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Заполнить данные получателя')
    def fill_customer(self, order):
        self.fill(OrderLocators.NAME, order['name'])
        self.fill(OrderLocators.SURNAME, order['surname'])
        self.fill(OrderLocators.ADDRESS, order['address'])
        self.click(OrderLocators.STATION)
        self.fill(OrderLocators.STATION, order['station'])
        self.click(OrderLocators.station_option(order['station']))
        self.fill(OrderLocators.PHONE, order['phone'])
        self.click(OrderLocators.NEXT)

    @allure.step('Заполнить параметры аренды')
    def fill_rental(self, order):
        delivery = (date.today() + timedelta(days=order['days'])).strftime('%d.%m.%Y')
        self.fill(OrderLocators.DATE, delivery)
        self.press_key(OrderLocators.DATE, Keys.ENTER)
        self.click(OrderLocators.PERIOD)
        self.click(OrderLocators.period_option(order['period']))
        self.click(OrderLocators.color_option(order['color']))
        self.fill(OrderLocators.COMMENT, order['comment'])

    @allure.step('Подтвердить заказ')
    def confirm(self):
        self.click(OrderLocators.SUBMIT)
        self.click(OrderLocators.YES)

    @allure.step('Получить сообщение об оформлении заказа')
    def success_message(self):
        return self.get_text(OrderLocators.SUCCESS)
