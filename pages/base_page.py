from urllib.parse import urlparse
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))


    def click(self, locator):
        element = self.visible(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            element
        )

        def is_unobstructed(driver):
            element = EC.element_to_be_clickable(locator)(driver)
            if not element:
                return False
            return element if driver.execute_script(
                """
                const rect = arguments[0].getBoundingClientRect();
                const target = document.elementFromPoint(
                    rect.left + rect.width / 2,
                    rect.top + rect.height / 2
                );
                return target !== null && arguments[0].contains(target);
                """,
                element
            ) else False

        self.wait.until(is_unobstructed).click()


    def fill(self, locator, value):
        element = self.visible(locator)
        element.clear()
        element.send_keys(value)

    def open_url(self, url):
        self.driver.get(url)

    def has_element(self, locator):
        return bool(self.driver.find_elements(*locator))

    def get_text(self, locator):
        return self.visible(locator).text

    def press_key(self, locator, key):
        self.visible(locator).send_keys(key)

    def current_url(self):
        return self.driver.current_url

    def wait_for_url(self, url):
        self.wait.until(EC.url_to_be(url))

    def wait_for_url_part(self, part):
        self.wait.until(EC.url_contains(part))

    def window_handles(self):
        return set(self.driver.window_handles)

    def switch_to_new_window(self, previous):
        self.wait.until(EC.new_window_is_opened(list(previous)))
        new_window = (self.window_handles() - previous).pop()
        self.driver.switch_to.window(new_window)

    def wait_for_host(self, hosts):
        self.wait.until(lambda driver: urlparse(driver.current_url).hostname in hosts)
