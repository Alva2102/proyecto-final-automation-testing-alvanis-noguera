import os
import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.helpers import logger

# URL base del sitio a automatizar
BASE_URL = "https://www.saucedemo.com"


@pytest.fixture(scope="function")
def driver():
    """
    Fixture que abre Chrome antes de cada test y lo cierra al terminar.
    scope="function" garantiza que cada test tenga su propio navegador limpio,
    sin estado compartido entre tests.
    """
    options = webdriver.ChromeOptions()

    # Desactivar todos los popups y notificaciones de Chrome
    options.add_argument("--disable-save-password-bubble")
    options.add_argument("--disable-notifications")
    options.add_argument("--no-first-run")
    options.add_argument("--disable-default-apps")
    options.add_argument("--disable-infobars")
    options.add_argument("--password-store=basic")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2
    })
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    driver_path = ChromeDriverManager().install()

    if not driver_path.endswith(".exe"):
        driver_dir = os.path.dirname(driver_path)
        for archivo in os.listdir(driver_dir):
            if archivo == "chromedriver.exe":
                driver_path = os.path.join(driver_dir, archivo)
                break

    service = Service(driver_path)
    browser = webdriver.Chrome(service=service, options=options)
    browser.maximize_window()
    browser.get(BASE_URL)

    logger.info(f"Navegador abierto en: {BASE_URL}")
    yield browser

    logger.info("Cerrando navegador")
    browser.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook de Pytest que captura un screenshot automaticamente cuando un test falla.
    El nombre del archivo incluye fecha, hora y nombre del test
    para facilitar la identificacion del fallo.
    Formato: YYYYMMDD_HHMMSS_FAIL_nombre_del_test.png
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            folder = "screenshots"
            os.makedirs(folder, exist_ok=True)

            # Nombre con fecha, hora y nombre del test
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            test_name = item.name.replace(" ", "_")
            screenshot_path = f"{folder}/{timestamp}_FAIL_{test_name}.png"

            driver.save_screenshot(screenshot_path)
            logger.error(f"Test fallido. Screenshot: {screenshot_path}")
