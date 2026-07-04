from selenium.webdriver.common.by import By
from utils.helpers import wait_for_element, click_element, logger


class CartPage:
    """
    Page Object de la pagina del carrito de saucedemo.com.
    Contiene los selectores y acciones disponibles en el carrito.
    """

    TITULO_CARRITO  = (By.CLASS_NAME, "title")
    ITEM_CARRITO    = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    ITEMS_LISTA     = (By.CLASS_NAME, "cart_item")
    BOTON_CHECKOUT  = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver

    def obtener_titulo(self):
        """Retorna el titulo de la pagina del carrito."""
        return wait_for_element(self.driver, self.TITULO_CARRITO).text

    def obtener_items(self):
        """Retorna la lista de items en el carrito."""
        return self.driver.find_elements(*self.ITEMS_LISTA)

    def primer_item_visible(self):
        """Retorna True si hay al menos un item visible en el carrito."""
        try:
            wait_for_element(self.driver, self.ITEM_CARRITO, timeout=5)
            logger.info("Item encontrado en el carrito")
            return True
        except Exception:
            logger.warning("No se encontro ningun item en el carrito")
            return False

    def ir_a_checkout(self):
        """Hace clic en el boton de checkout para iniciar el proceso de compra."""
        logger.info("Iniciando proceso de checkout")
        click_element(self.driver, self.BOTON_CHECKOUT)
