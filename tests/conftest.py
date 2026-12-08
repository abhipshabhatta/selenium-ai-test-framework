
import os

import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    # Choose the browser from an environment variable
    browser_name = os.getenv(
        "TEST_BROWSER", "safari"
    ).lower()

    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        browser = webdriver.Chrome(options=options)

    elif browser_name == "safari":
        browser = webdriver.Safari()

    else:
        raise ValueError(
            f"Unsupported browser: {browser_name}"
        )

    try:
        yield browser
    finally:
        browser.quit()
