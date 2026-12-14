
import os
import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage


def test_valid_login(driver):
    username = os.getenv("ORANGEHRM_USERNAME")
    password = os.getenv("ORANGEHRM_PASSWORD")

    if not username or not password:
        pytest.skip(
            "OrangeHRM demo credentials not configured"
        )

    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(username, password)

    dashboard = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//h6[normalize-space()='Dashboard']"
            )
        )
    )

    assert dashboard.is_displayed()
    assert "/dashboard/" in driver.current_url


def test_invalid_password(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(
        "Admin",
        "incorrect_password_for_testing"
    )

    error_message = login_page.get_error_message()

    assert "Invalid credentials" in error_message
    assert "/dashboard/" not in driver.current_url


def test_invalid_username(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(
        "incorrect_username_for_testing",
        "invalid_password_for_testing"
    )

    error_message = login_page.get_error_message()

    assert "Invalid credentials" in error_message
    assert "/dashboard/" not in driver.current_url
