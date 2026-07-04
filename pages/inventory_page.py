from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from utils.helpers import click_element, wait_for_element, logger


class InventoryPage:
    """
    Page Object de la pagina de inventario (catalogo) de saucedemo.com.
    Contiene todos los selectores y acciones disponibles en el catalogo,
    incluyendo navegacion por filtros de ordenamiento.
    """

    # Selectores del catalogo
    TITULO             = (By.CLASS_NAME, "title")
    LISTA_PRODUCTOS    = (By.CLASS_NAME, "inventory_item")
    NOMBRE_PRODUCTO    = (By.CLASS_NAME, "inventory_item_name")
    PRECIO_PRODUCTO    = (By.CLASS_NAME, "inventory_item_price")
    BOTON_ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    BOTON_ADD_BIKE     = (By.ID, "add-to-cart-sauce-labs-bike-light")
    BADGE_CARRITO      = (By.CLASS_NAME, "shopping_cart_badge")
    ICONO_CARRITO      = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BURGER        = (By.ID, "react-burger-menu-btn")
    FILTRO             = (By.CLASS_NAME, "product_sort_container")

    def __init__(self, driver):
        self.driver = driver

    def obtener_titulo(self):
        """Retorna el texto del titulo de la pagina."""
        return wait_for_element(self.driver, self.TITULO).text

    def obtener_productos(self):
        """Retorna la lista de elementos de producto en la pagina."""
        return self.driver.find_elements(*self.LISTA_PRODUCTOS)

    def obtener_primer_nombre(self):
        """Retorna el nombre del primer producto en el catalogo."""
        return self.driver.find_elements(*self.NOMBRE_PRODUCTO)[0].text

    def obtener_primer_precio(self):
        """Retorna el precio del primer producto en el catalogo."""
        return self.driver.find_elements(*self.PRECIO_PRODUCTO)[0].text

    def obtener_todos_los_nombres(self):
        """Retorna una lista con los nombres de todos los productos."""
        elementos = self.driver.find_elements(*self.NOMBRE_PRODUCTO)
        return [e.text for e in elementos]

    def obtener_todos_los_precios(self):
        """Retorna una lista con los precios de todos los productos como float."""
        elementos = self.driver.find_elements(*self.PRECIO_PRODUCTO)
        # Removemos el simbolo $ y convertimos a numero para poder comparar
        return [float(e.text.replace("$", "")) for e in elementos]

    def aplicar_filtro(self, valor):
        """
        Aplica un filtro de ordenamiento al catalogo.
        Valores disponibles: 'az', 'za', 'lohi', 'hilo'
        az   = Nombre A a Z
        za   = Nombre Z a A
        lohi = Precio menor a mayor
        hilo = Precio mayor a menor
        """
        logger.info(f"Aplicando filtro: {valor}")
        filtro_elemento = wait_for_element(self.driver, self.FILTRO)
        select = Select(filtro_elemento)
        select.select_by_value(valor)

    def agregar_backpack(self):
        """Agrega el producto Sauce Labs Backpack al carrito."""
        logger.info("Agregando Backpack al carrito")
        click_element(self.driver, self.BOTON_ADD_BACKPACK)

    def agregar_bike_light(self):
        """Agrega el producto Sauce Labs Bike Light al carrito."""
        logger.info("Agregando Bike Light al carrito")
        click_element(self.driver, self.BOTON_ADD_BIKE)

    def obtener_badge_carrito(self):
        """Retorna el numero que muestra el badge del carrito."""
        return wait_for_element(self.driver, self.BADGE_CARRITO).text

    def ir_al_carrito(self):
        """Hace clic en el icono del carrito para navegar a el."""
        logger.info("Navegando al carrito")
        click_element(self.driver, self.ICONO_CARRITO)

    def menu_visible(self):
        """Retorna True si el menu hamburguesa esta visible."""
        try:
            wait_for_element(self.driver, self.MENU_BURGER, timeout=5)
            return True
        except Exception:
            return False

    def filtro_visible(self):
        """Retorna True si el filtro de ordenamiento esta visible."""
        try:
            wait_for_element(self.driver, self.FILTRO, timeout=5)
            return True
        except Exception:
            return False
