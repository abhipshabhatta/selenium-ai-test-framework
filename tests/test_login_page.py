
from pages.login_page import LoginPage


def test_login_page_loads(driver):
    login_page = LoginPage(driver)

    login_page.open()

    assert login_page.username_is_visible()
    assert login_page.password_is_visible()
