
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class LoginPage:

    # Locators
    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_user_id(self, user_id):
        element = self.wait.until(
            EC.visibility_of_element_located(self.USER_ID)
        )
        element.clear()
        element.send_keys(user_id)

    def enter_password(self, password):
        element = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD)
        )
        element.clear()
        element.send_keys(password)

    def click_login(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        ).click()

    def click_reset(self):
        self.wait.until(
            EC.element_to_be_clickable(self.RESET_BUTTON)
        ).click()

    def is_element_displayed(self, locator):
        try:
            return self.wait.until(
                EC.visibility_of_element_located(locator)
            ).is_displayed()
        except TimeoutException:
            return False

    def verify_login_elements(self):
        return (
            self.is_element_displayed(self.USER_ID)
            and self.is_element_displayed(self.PASSWORD)
            and self.is_element_displayed(self.LOGIN_BUTTON)
            and self.is_element_displayed(self.RESET_BUTTON)
        )
