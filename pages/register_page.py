from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class RegisterPage:
    first_name_input = (By.NAME, "firstName")
    last_name_input = (By.NAME, "lastName")
    username_input = (By.NAME, "username")
    domain_input = (By.NAME, "domain")
    password_input = (By.NAME, "password")

    submit_button = (By.XPATH, "//button[@type='submit' and normalize-space()='Register']")

    success_modal = (By.XPATH, "//div[contains(@class,'modal') and contains(.,'User created')]")
    error_message = (By.XPATH, "//p[contains(@class,'text-red') or contains(@class,'error')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def register_user(self, first_name, last_name, username, domain, password, role=""):
        self.driver.find_element(*self.first_name_input).send_keys(first_name)
        self.driver.find_element(*self.last_name_input).send_keys(last_name)
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.domain_input).send_keys(domain)
        self.driver.find_element(*self.password_input).send_keys(password)


  
        btn = self.driver.find_element(*self.submit_button)
        if btn.is_enabled():
            btn.click()

    def get_response_error_text(self):
        try:
            elem = self.wait.until(EC.presence_of_element_located(self.error_message))
            return elem.text.strip()
        except:
            return ""
