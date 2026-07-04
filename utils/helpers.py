import os
import time
import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


# Creamos la carpeta reports antes de configurar el logger
os.makedirs("reports", exist_ok=True)

# Configuracion del sistema de logging
# Registra cada paso importante durante la ejecucion en archivo y consola
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("reports/ejecucion.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Tiempo de espera por defecto para todos los waits explicitos
DEFAULT_WAIT = 10


def wait_for_element(driver, locator, timeout=DEFAULT_WAIT):
    """
    Espera hasta que un elemento sea visible en la pagina.

    driver  : instancia del navegador
    locator : tupla con (By.X, "valor"), ejemplo: (By.ID, "user-name")
    timeout : segundos maximos de espera antes de lanzar error
    """
    try:
        logger.info(f"Esperando elemento: {locator}")
        element = WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
        return element
    except TimeoutException:
        logger.error(f"Timeout: el elemento {locator} no aparecio en {timeout}s")
        raise TimeoutException(
            f"El elemento {locator} no aparecio en {timeout} segundos."
        )


def click_element(driver, locator, timeout=DEFAULT_WAIT):
    """
    Espera que un elemento sea clickeable y hace clic en el.
    Garantiza que el elemento este listo antes de interactuar.
    """
    logger.info(f"Haciendo clic en: {locator}")
    element = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )
    element.click()
    return element


def fill_text(driver, locator, text, timeout=DEFAULT_WAIT):
    """
    Espera un campo de texto, lo limpia y escribe el valor indicado.
    Siempre limpiamos con clear() antes de escribir para evitar texto previo.
    """
    logger.info(f"Escribiendo '{text}' en: {locator}")
    element = wait_for_element(driver, locator, timeout)
    element.clear()
    element.send_keys(text)
    return element


def take_screenshot(driver, test_name="screenshot"):
    """
    Guarda una captura de pantalla en la carpeta screenshots/.
    El nombre incluye fecha, hora y nombre del test para identificacion.
    """
    folder = "screenshots"
    os.makedirs(folder, exist_ok=True)

    # Formato: YYYYMMDD_HHMMSS_nombre_del_test.png
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    nombre_limpio = test_name.replace(" ", "_")
    filename = f"{folder}/{timestamp}_{nombre_limpio}.png"

    driver.save_screenshot(filename)
    logger.info(f"Screenshot guardado: {filename}")
    return filename
