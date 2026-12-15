import allure
from urllib.parse import urlparse
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from data import BASE_URL


class HeaderPage(BasePage):
    SCOOTER = (By.CSS_SELECTOR, 'a[class*="Header_LogoScooter"]')
    YANDEX = (By.CSS_SELECTOR, 'a[class*="Header_LogoYandex"]')

    @allure.step('Перейти на главную по логотипу Самоката')
    def go_to_scooter(self):
        self.click(self.SCOOTER)
        self.wait.until(EC.url_to_be(BASE_URL))
        return self.driver.current_url

    @allure.step('Открыть Дзен в новом окне по логотипу Яндекса')
    def go_to_dzen(self):
        previous = set(self.driver.window_handles)
        self.click(self.YANDEX)
        self.wait.until(EC.new_window_is_opened(list(previous)))
        new_window = (set(self.driver.window_handles) - previous).pop()
        self.driver.switch_to.window(new_window)
        self.wait.until(lambda d: urlparse(d.current_url).hostname in ('dzen.ru', 'www.dzen.ru'))
        return self.driver.current_url
