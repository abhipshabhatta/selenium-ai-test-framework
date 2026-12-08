
import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    # Start Safari before each test
    browser = webdriver.Safari()

    # Give the test access to the browser
    yield browser

    # Close Safari after each test
    browser.quit()
