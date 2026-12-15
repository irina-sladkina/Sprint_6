from datetime import date, timedelta
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class OrderPage(BasePage):
    NAME = (By.XPATH, '//input[contains(@placeholder,"Имя")]')
    SURNAME = (By.XPATH, '//input[contains(@placeholder,"Фамилия")]')
    ADDRESS = (By.XPATH, '//input[contains(@placeholder,"Адрес")]')
    STATION = (By.XPATH, '//input[contains(@placeholder,"Станция метро")]')
    PHONE = (By.XPATH, '//input[contains(@placeholder,"Телефон")]')
    NEXT = (By.XPATH, '//button[normalize-space()="Далее"]')
    DATE = (By.XPATH, '//input[contains(@placeholder,"Когда привезти")]')
    PERIOD = (By.CLASS_NAME, 'Dropdown-control')
    COMMENT = (By.XPATH, '//input[contains(@placeholder,"Комментарий")]')
    SUBMIT = (By.XPATH, '//div[contains(@class,"Order_Buttons")]//button[normalize-space()="Заказать"]')
    YES = (By.XPATH, '//button[normalize-space()="Да"]')
    SUCCESS = (By.XPATH, '//div[contains(@class,"Order_ModalHeader") and contains(.,"Заказ оформлен")]')

    @allure.step('Заполнить данные получателя')
    def fill_customer(self, order):
        self.fill(self.NAME, order['name'])
        self.fill(self.SURNAME, order['surname'])
        self.fill(self.ADDRESS, order['address'])
        self.fill(self.STATION, order['station'])
        self.click((By.XPATH, f'//button[.//div[normalize-space()="{order["station"]}"]]'))
        self.fill(self.PHONE, order['phone'])
        self.click(self.NEXT)

    @allure.step('Заполнить параметры аренды')
    def fill_rental(self, order):
        delivery = (date.today() + timedelta(days=order['days'])).strftime('%d.%m.%Y')
        self.fill(self.DATE, delivery)
        self.visible(self.DATE).send_keys(Keys.ENTER)
        self.click(self.PERIOD)
        self.click((By.XPATH, f'//div[contains(@class,"Dropdown-option") and normalize-space()="{order["period"]}"]'))
        self.click((By.ID, order['color']))
        self.fill(self.COMMENT, order['comment'])

    @allure.step('Подтвердить заказ')
    def confirm(self):
        self.click(self.SUBMIT)
        self.click(self.YES)

    @allure.step('Получить сообщение об оформлении заказа')
    def success_message(self):
        return self.visible(self.SUCCESS).text
