import os
import re
import pytest
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from utils.logger import get_logger

def pytest_addoption(parser):
    parser.addoption("--base-url", action="store", default="https://www.saucedemo.com/",
                     help="Base URL for the application under test")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run browser in headless mode")
def pytest_addoption(parser):
    # NO agregamos --base-url para evitar conflicto con otros plugins/conftests
    parser.addini("base_url", "Base URL for the app under test", default="https://www.saucedemo.com/")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run browser in headless mode")

@pytest.fixture(scope="session")
def base_url(pytestconfig):
    return pytestconfig.getoption("--base-url")

@pytest.fixture(scope="session")
def logger():
    return get_logger("pytest")

@pytest.fixture(scope="function")
def driver(pytestconfig, logger):
    headless = pytestconfig.getoption("--headless")

    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1400,900")
    if headless:
        # new headless mode (Chrome)
        options.add_argument("--headless=new")

    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(0)  # use explicit waits in tests
    logger.info("Browser started")

    yield driver

    logger.info("Browser quit")
    driver.quit()

@pytest.fixture(scope="function")
def logged_in_driver(driver, base_url, logger):
    """Provides a driver already logged into SauceDemo using valid credentials."""
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    driver.get(base_url)

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))
    logger.info("Logged in successfully (redirected to /inventory.html)")
    return driver

def _safe_filename(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9._-]+", "_", value).strip("_")
    return value[:120] if len(value) > 120 else value

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture screenshot automatically on UI test failure."""
    outcome = yield
    rep = outcome.get_result()

    if rep.when != "call":
        return

    driver = item.funcargs.get("driver")
    if driver is None:
        # tests that use logged_in_driver still have 'driver' fixture in funcargs (through dependency),
        # but keep this guard anyway.
        driver = item.funcargs.get("logged_in_driver")

    if rep.failed and driver is not None:
        os.makedirs("screenshots", exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        test_name = _safe_filename(item.nodeid)
        path = os.path.join("screenshots", f"{test_name}_{ts}.png")
        try:
            driver.save_screenshot(path)
        except Exception:
            # do not break the test run if screenshot fails
            pass
