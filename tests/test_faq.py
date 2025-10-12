import pytest
from pages.faq_page import FAQPage
from data import QUESTIONS  # Импорт тестовых данных

class TestFAQ:
    @pytest.mark.parametrize("index,expected", QUESTIONS)
    def test_faq_questions(self, driver, index, expected):
        faq = FAQPage(driver)
        faq.click_question(index)
        answer = faq.get_answer_text(index)
        assert expected in answer