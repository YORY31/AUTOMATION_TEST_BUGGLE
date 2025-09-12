# tests/test_register.py
import pytest
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from utils.config import LOGIN_URL, REGISTER_URL, SUPERADMIN_EMAIL, SUPERADMIN_PASSWORD

@pytest.mark.smoke
def test_register_invalido_superadmin(driver):
    """Intento de registro con SuperAdmin -> debería fallar"""
    login_page = LoginPage(driver)
    login_page.open(LOGIN_URL)

    # login como SuperAdmin
    login_page.login(SUPERADMIN_EMAIL, SUPERADMIN_PASSWORD)

 
    driver.get(REGISTER_URL)
    reg = RegisterPage(driver)

    # datos de prueba
    new_user = {
        "firstName": "AutoTest",
        "lastName": "User",
        "username": "autotest.user@example.com",
        "domain": "buggle.com",
        "password": "ssw0rd!",
        "role": "Dev"   
    }

    reg.register_user(
        new_user["firstName"],
        new_user["lastName"],
        new_user["username"],
        new_user["domain"],
        new_user["password"],
        new_user["role"]
    )

    # verificamos que NO aparece modal de éxito
    assert len(driver.find_elements(*RegisterPage.success_modal)) == 0, \
        "El usuario se registró con exito, pero se esperaba fallo."

    #sí aparece mensaje de error
    assert reg.get_response_error_text() != "", \
        "No se mostro mensaje de error en el registro inválido."
