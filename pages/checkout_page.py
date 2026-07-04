from selenium.webdriver.common.by import By
from utils.helpers import fill_text, click_element, wait_for_element, logger


class CheckoutPage:
    """
    Page Object de las paginas de checkout de saucedemo.com.
    El checkout tiene dos pasos:
    - Paso 1: Ingresar datos personales (nombre, apellido, codigo postal)
    - Paso 2: Resumen de la orden antes de confirmar
    """

    # Selectores del paso 1: datos de envio
    CAMPO_NOMBRE        = (By.ID, "first-name")
    CAMPO_APELLIDO      = (By.ID, "last-name")
    CAMPO_POSTAL        = (By.ID, "postal-code")
    BOTON_CONTINUE      = (By.ID, "continue")
    MENSAJE_ERROR       = (By.CSS_SELECTOR, "[data-test='error']")

    # Selectores del paso 2: resumen de la orden
    TITULO_OVERVIEW     = (By.CLASS_NAME, "title")
    TOTAL_LABEL         = (By.CLASS_NAME, "summary_total_label")
    BOTON_FINISH        = (By.ID, "finish")

    # Selector de la pagina de confirmacion
    TITULO_COMPLETO     = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver

    def completar_informacion(self, nombre, apellido, codigo_postal):
        """
        Completa el formulario del paso 1 del checkout con los datos de envio.
        """
        logger.info(f"Completando datos de checkout: {nombre} {apellido}")
        fill_text(self.driver, self.CAMPO_NOMBRE, nombre)
        fill_text(self.driver, self.CAMPO_APELLIDO, apellido)
        fill_text(self.driver, self.CAMPO_POSTAL, codigo_postal)

    def continuar(self):
        """Hace clic en el boton Continue para pasar al resumen."""
        logger.info("Haciendo clic en Continue")
        click_element(self.driver, self.BOTON_CONTINUE)

    def finalizar(self):
        """Hace clic en el boton Finish para confirmar la compra."""
        logger.info("Haciendo clic en Finish")
        click_element(self.driver, self.BOTON_FINISH)

    def obtener_titulo(self):
        """Retorna el titulo de la pagina actual del checkout."""
        return wait_for_element(self.driver, self.TITULO_OVERVIEW).text

    def obtener_total(self):
        """Retorna el texto del total de la orden en el resumen."""
        return wait_for_element(self.driver, self.TOTAL_LABEL).text

    def obtener_confirmacion(self):
        """Retorna el texto de confirmacion de orden completada."""
        return wait_for_element(self.driver, self.TITULO_COMPLETO).text

    def error_visible(self):
        """Retorna True si hay un mensaje de error en el formulario."""
        try:
            wait_for_element(self.driver, self.MENSAJE_ERROR, timeout=5)
            return True
        except Exception:
            return False

    def obtener_mensaje_error(self):
        """Retorna el texto del mensaje de error."""
        return wait_for_element(self.driver, self.MENSAJE_ERROR).text
