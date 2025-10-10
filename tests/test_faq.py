import pytest
from pages.faq_page import FAQPage

QUESTIONS = [
    (0, "Сутки — 400 рублей. Оплата курьеру — наличными или картой."),
    (1, "Можно ли заказать несколько самокатов? — Да, можно.")
]

class TestFAQ:
    @pytest.mark.parametrize("index,expected", QUESTIONS)
    def test_faq_questions(self, driver, index, expected):
        faq = FAQPage(driver)
        faq.click_question(index)
        answer = faq.get_answer_text(index)
        assert expected in answer