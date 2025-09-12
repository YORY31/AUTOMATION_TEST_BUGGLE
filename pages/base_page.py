# pages/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

class BasePage:
    def __init__(self, driver, timeout: int = 25):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)
        
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    def find(self, locator):
        """Devuelve el elemento y espera a que sea visible."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        el.click()

    def type(self, locator, text: str):
        el = self.find(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text

    def wait_for_url_change(self, old_url: str, timeout: int = 10):
        WebDriverWait(self.driver, timeout).until(lambda d: d.current_url != old_url)
