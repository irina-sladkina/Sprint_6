from urllib.parse import urlparse
import allure
from data import BASE_URL
from pages.main_page import MainPage
from pages.header_page import HeaderPage


@allure.feature('Навигация по логотипам')
class TestNavigation:
    @allure.title('Логотип Самоката возвращает на главную')
    def test_scooter_logo(self, driver):
        main = MainPage(driver)
        main.open()
        main.start_order('top')
        assert HeaderPage(driver).go_to_scooter() == BASE_URL

    @allure.title('Логотип Яндекса открывает главную Дзена в новой вкладке')
    def test_yandex_logo(self, driver):
        MainPage(driver).open()
        url = urlparse(HeaderPage(driver).go_to_dzen())
        assert url.hostname in ('dzen.ru', 'www.dzen.ru') and url.path in ('', '/')
