import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.ui
def test_add_first_product_to_cart(logged_in_driver):
    """Agregar el primer producto, validar badge del carrito y presencia del item en /cart.html."""
    driver = logged_in_driver

    first_add_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".inventory_item button.btn_inventory"))
    )
    first_add_btn.click()

    badge = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )
    assert badge.text.strip() == "1", "El contador del carrito no incrementó a 1"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    WebDriverWait(driver, 10).until(EC.url_contains("/cart.html"))

    items = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(items) >= 1, "No hay items en el carrito"
