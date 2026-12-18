import allure
from locators.header_locators import HeaderLocators
from pages.base_page import BasePage
from data import BASE_URL


class HeaderPage(BasePage):

    @allure.step('Перейти на главную по логотипу Самоката')
    def go_to_scooter(self):
        self.click(HeaderLocators.SCOOTER)
        self.wait_for_url(BASE_URL)
        return self.current_url()

    @allure.step('Открыть Дзен в новом окне по логотипу Яндекса')
    def go_to_dzen(self):
        previous = self.window_handles()
        self.click(HeaderLocators.YANDEX)
        self.switch_to_new_window(previous)
        self.wait_for_host(('dzen.ru', 'www.dzen.ru'))
        return self.current_url()
