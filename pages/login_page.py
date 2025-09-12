# pages/login_page.py
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class LoginPage(BasePage):
   
    EMAIL_INPUT = (By.XPATH, "//input[@id='email' or @name='email' or contains(@placeholder,'Enter your email') or @type='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password' or @name='password' or contains(@placeholder,'Enter your password') or @type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Log in' or contains(., 'Log in')]")
    ERROR_MESSAGE = (By.XPATH, "//p[contains(@class,'text-red-500') and contains(., 'Login error')]")

    def open(self, url: str):
        super().open(url)

    def submit_credentials(self, email: str, password: str):
        """Enviar credenciales sin esperar redirect (útil para negativos)."""
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def login(self, email: str, password: str):
        """Enviar credenciales y esperar redirect (util para login valido)."""
        old = self.driver.current_url
        self.submit_credentials(email, password)
        
        try:
            self.wait_for_url_change(old, timeout=15)
        except Exception:
            
            pass

    def get_error_text(self):
        try:
            return self.get_text(self.ERROR_MESSAGE)
        except Exception:
            return ""
