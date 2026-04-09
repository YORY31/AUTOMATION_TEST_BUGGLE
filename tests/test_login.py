from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class LoginPage:
    # Locators — single source of truth. Change here, nowhere else.
    _EMAIL_INPUT    = (By.CSS_SELECTOR, "input[type='email']")
    _PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    _SUBMIT_BUTTON  = (By.CSS_SELECTOR, "button[type='submit']")
    _ERROR_MESSAGE  = (By.CSS_SELECTOR, ".error-message")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str) -> None:
        self.driver.get(url)

    def submit_credentials(self, email: str, password: str) -> None:
        self.wait.until(EC.element_to_be_clickable(self._EMAIL_INPUT)).send_keys(email)
        self.wait.until(EC.element_to_be_clickable(self._PASSWORD_INPUT)).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self._SUBMIT_BUTTON)).click()

    def get_error_text(self) -> str:
        """
        Wait for the error element to become visible, then return its text.
        Returns empty string if the element never appears (timeout).
        The test must NOT manage wait logic — that belongs here.
        """
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(self._ERROR_MESSAGE)
            )
            return element.text.strip()
        except TimeoutException:
            return ""
