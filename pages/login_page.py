
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://opensource-demo.orangehrmlive.com/"

    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")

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
