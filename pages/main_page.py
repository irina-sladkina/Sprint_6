import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from data import BASE_URL
from pages.base_page import BasePage


class MainPage(BasePage):
    COOKIE = (By.ID, 'rcc-confirm-button')
    TOP_ORDER = (By.XPATH, '//div[contains(@class,"Header_Header")]//button[normalize-space()="Заказать"]')
    BOTTOM_ORDER = (By.XPATH, '//div[contains(@class,"Home_FinishButton")]//button[normalize-space()="Заказать"]')

    @allure.step('Открыть главную страницу')
    def open(self):
        self.driver.get(BASE_URL)
        self.visible(self.TOP_ORDER)
        if self.driver.find_elements(*self.COOKIE):
            self.click(self.COOKIE)

    @allure.step('Открыть вопрос №{index}')
    def faq_answer(self, index):
        self.click((By.ID, f'accordion__heading-{index}'))
        return self.visible((By.ID, f'accordion__panel-{index}')).text

    @allure.step('Начать заказ: {entry}')
    def start_order(self, entry):
        self.click({'top': self.TOP_ORDER, 'bottom': self.BOTTOM_ORDER}[entry])
        self.wait.until(EC.url_contains('/order'))
