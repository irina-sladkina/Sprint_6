import allure
from locators.main_locators import MainLocators
from data import BASE_URL
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Открыть главную страницу')
    def open(self):
        self.open_url(BASE_URL)
        self.visible(MainLocators.TOP_ORDER)
        if self.has_element(MainLocators.COOKIE):
            self.click(MainLocators.COOKIE)

    @allure.step('Открыть вопрос №{index}')
    def faq_answer(self, index):
        self.click(MainLocators.faq_heading(index))
        return self.get_text(MainLocators.faq_panel(index))

    @allure.step('Начать заказ: {entry}')
    def start_order(self, entry):
        self.click({'top': MainLocators.TOP_ORDER, 'bottom': MainLocators.BOTTOM_ORDER}[entry])
        self.wait_for_url_part('/order')
