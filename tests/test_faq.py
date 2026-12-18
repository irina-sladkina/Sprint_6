import allure
import pytest
from data import FAQ_ANSWERS
from pages.main_page import MainPage


@allure.feature('Вопросы о важном')
class TestFAQ:
    @pytest.mark.parametrize('index, expected', list(enumerate(FAQ_ANSWERS)),
                             ids=[f'question-{i+1}' for i in range(len(FAQ_ANSWERS))])
    @allure.title('При открытии вопроса отображается соответствующий ответ')
    def test_faq_answer(self, driver, index, expected):
        page = MainPage(driver)
        page.open()
        assert page.faq_answer(index) == expected
