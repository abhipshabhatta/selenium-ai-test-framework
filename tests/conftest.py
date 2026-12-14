
import os

import pytest
from selenium import webdriver
from pathlib import Path
from pytest_html import extras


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

    
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Allow Pytest to execute the test first
    outcome = yield
    report = outcome.get_result()

    # Capture screenshots only for failed test bodies
    if report.when != "call" or not report.failed:
        return

    # Find the Selenium browser used by the test
    driver = item.funcargs.get("driver")

    if driver is None:
        return

    # Create the screenshots directory
    screenshot_dir = (
        Path(__file__).resolve().parents[1]
        / "reports"
        / "screenshots"
    )
    screenshot_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    # Use a unique screenshot filename
    import uuid

    screenshot_name = (
        f"{item.name}_{uuid.uuid4().hex[:8]}.png"
    )

    screenshot_path = (
        screenshot_dir / screenshot_name
    )

    try:
        # Capture screenshot and save it locally
        screenshot = driver.get_screenshot_as_base64()

        import base64

        screenshot_path.write_bytes(
            base64.b64decode(screenshot)
        )

        # Attach screenshot to pytest-html report
        report.extras = (
            getattr(report, "extras", [])
            + [
                extras.png(
                    screenshot,
                    name="Failure screenshot"
                )
            ]
        )

        print(
            f"\nScreenshot saved: {screenshot_path}"
        )

    except Exception as error:
        print(
            f"\nCould not capture screenshot: {error}"
        )
