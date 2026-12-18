from selenium.webdriver.common.by import By


class HeaderLocators:
    SCOOTER = (By.CSS_SELECTOR, 'a[class*="Header_LogoScooter"]')
    YANDEX = (By.CSS_SELECTOR, 'a[class*="Header_LogoYandex"]')
