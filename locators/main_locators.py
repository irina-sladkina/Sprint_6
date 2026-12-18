from selenium.webdriver.common.by import By


class MainLocators:
    COOKIE = (By.ID, 'rcc-confirm-button')
    TOP_ORDER = (By.XPATH, '//div[contains(@class,"Header_Header")]//button[normalize-space()="Заказать"]')
    BOTTOM_ORDER = (By.XPATH, '//div[contains(@class,"Home_FinishButton")]//button[normalize-space()="Заказать"]')

    @staticmethod
    def faq_heading(index):
        return By.ID, f'accordion__heading-{index}'

    @staticmethod
    def faq_panel(index):
        return By.ID, f'accordion__panel-{index}'
