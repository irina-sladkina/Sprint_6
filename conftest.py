import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    browser = webdriver.Firefox()
    try:
        browser.set_window_size(1440, 1000)
        yield browser
    finally:
        browser.quit()
