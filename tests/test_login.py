# tests/test_login.py
import pytest
from pages.login_page import LoginPage
from utils.config import LOGIN_URL, ADMIN_EMAIL

def test_login_invalido(driver):
    """Login con password inválida — test negativo UI."""
    login_page = LoginPage(driver)
    login_page.open(LOGIN_URL)

    login_page.submit_credentials(ADMIN_EMAIL, "PasswordIncorrecta123")

    #  mensaje de error 
    error_text = login_page.get_error_text()
    # esperar un poco con el wait de la pgina
    if not error_text:
        try:
            login_page.wait.until(lambda d: login_page.get_error_text() != "")
            error_text = login_page.get_error_text()
        except Exception:
            error_text = login_page.get_error_text()

    assert error_text != "", f"No se mostro mensaje de error en login inválido. (texto: '{error_text}')"
    # opcional: comprobar palabra clave
    assert "login error" in error_text.lower() or "invalid" in error_text.lower() or "credentials" in error_text.lower()
