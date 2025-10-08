try:
    from .main_page import MainPage
    from .faq_page import FAQPage
    from .order_page import OrderPage
except ImportError:
    pass

__all__ = ["MainPage", "FAQPage", "OrderPage"]