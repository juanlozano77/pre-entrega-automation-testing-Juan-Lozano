import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.ui
def test_login_ok(driver, base_url):
    """Login con credenciales válidas y validaciones mínimas: /inventory.html, título y header."""
    driver.get(base_url)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))
    assert "/inventory.html" in driver.current_url, "No redirigió a /inventory.html"

    WebDriverWait(driver, 10).until(EC.title_is("Swag Labs"))
    assert driver.title == "Swag Labs", "El título no es 'Swag Labs'"

    header = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "title"))
    )
    assert header.text.strip() == "Products", "No aparece el encabezado 'Products'"
