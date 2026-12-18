from selenium.webdriver.common.by import By


class OrderLocators:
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

    @staticmethod
    def station_option(station):
        return By.XPATH, f'//button[.//div[normalize-space()="{station}"]]'

    @staticmethod
    def period_option(period):
        return By.XPATH, f'//div[contains(@class,"Dropdown-option") and normalize-space()="{period}"]'

    @staticmethod
    def color_option(color):
        return By.ID, color
