
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://opensource-demo.orangehrmlive.com/"

    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (
        By.CSS_SELECTOR,
        "button[type='submit']"
    )
    ERROR_MESSAGE = (
        By.CSS_SELECTOR,
        ".oxd-alert-content-text"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get(self.URL)

    def username_is_visible(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.USERNAME
            )
        )
        return element.is_displayed()

    def password_is_visible(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.PASSWORD
            )
        )
        return element.is_displayed()

    def login(self, username, password):
        self.wait.until(
            EC.visibility_of_element_located(
                self.USERNAME
            )
        ).send_keys(username)

        self.driver.find_element(
            *self.PASSWORD
        ).send_keys(password)

        self.driver.find_element(
            *self.LOGIN_BUTTON
        ).click()

    def get_error_message(self):
        error = self.wait.until(
            EC.visibility_of_element_located(
                self.ERROR_MESSAGE
            )
        )
        return error.text
