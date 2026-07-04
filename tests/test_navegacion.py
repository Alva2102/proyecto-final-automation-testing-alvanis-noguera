from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.helpers import logger

# Credenciales validas reutilizadas en todos los tests de esta suite
USUARIO  = "standard_user"
PASSWORD = "secret_sauce"


def test_navegacion_catalogo_completo(driver):
    """
    TC-UI-05: Verifica que el catalogo carga con todos sus elementos correctamente.

    Pasos:
    1. Hacer login con usuario valido
    2. Validar titulo 'Products'
    3. Validar que hay 6 productos visibles
    4. Validar que el menu hamburguesa esta presente
    5. Validar que el filtro de ordenamiento esta presente
    6. Listar nombre y precio del primer producto
    """
    logger.info("=== TC-UI-05: Navegacion catalogo completo ===")

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.login(USUARIO, PASSWORD)

    # Validamos el titulo de la pagina
    titulo = inventory_page.obtener_titulo()
    assert titulo == "Products", f"Titulo incorrecto: '{titulo}'"

    # Validamos que hay exactamente 6 productos en el catalogo
    productos = inventory_page.obtener_productos()
    assert len(productos) == 6, f"Se esperaban 6 productos pero hay: {len(productos)}"

    # Validamos elementos de navegacion de la interfaz
    assert inventory_page.menu_visible(), "El menu hamburguesa no esta visible"
    assert inventory_page.filtro_visible(), "El filtro de ordenamiento no esta visible"

    # Listamos nombre y precio del primer producto
    nombre = inventory_page.obtener_primer_nombre()
    precio = inventory_page.obtener_primer_precio()
    logger.info(f"Primer producto: {nombre} — {precio}")

    assert nombre != "", "El nombre del primer producto esta vacio"
    assert precio != "", "El precio del primer producto esta vacio"

    logger.info("TC-UI-05: PASSED")


def test_navegacion_filtro_precio_menor_a_mayor(driver):
    """
    TC-UI-06: Verifica que el filtro ordena los productos de menor a mayor precio.

    Pasos:
    1. Hacer login
    2. Aplicar el filtro 'Price (low to high)'
    3. Obtener todos los precios
    4. Verificar que la lista de precios esta ordenada de menor a mayor
    """
    logger.info("=== TC-UI-06: Filtro precio menor a mayor ===")

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.login(USUARIO, PASSWORD)
    inventory_page.obtener_titulo()  # Esperamos que cargue la pagina

    # Aplicamos el filtro de precio menor a mayor
    inventory_page.aplicar_filtro("lohi")

    # Obtenemos todos los precios despues del filtro
    precios = inventory_page.obtener_todos_los_precios()
    logger.info(f"Precios despues del filtro lohi: {precios}")

    # Verificamos que los precios estan ordenados de menor a mayor
    assert precios == sorted(precios), (
        f"Los productos no estan ordenados por precio: {precios}"
    )

    logger.info("TC-UI-06: PASSED")


def test_navegacion_filtro_nombre_z_a(driver):
    """
    TC-UI-07: Verifica que el filtro ordena los productos de Z a A por nombre.

    Pasos:
    1. Hacer login
    2. Aplicar el filtro 'Name (Z to A)'
    3. Obtener todos los nombres
    4. Verificar que la lista de nombres esta en orden descendente
    """
    logger.info("=== TC-UI-07: Filtro nombre Z a A ===")

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.login(USUARIO, PASSWORD)
    inventory_page.obtener_titulo()

    # Aplicamos el filtro de nombre Z a A
    inventory_page.aplicar_filtro("za")

    # Obtenemos todos los nombres despues del filtro
    nombres = inventory_page.obtener_todos_los_nombres()
    logger.info(f"Nombres despues del filtro za: {nombres}")

    # Verificamos que los nombres estan en orden descendente
    assert nombres == sorted(nombres, reverse=True), (
        f"Los productos no estan ordenados de Z a A: {nombres}"
    )

    logger.info("TC-UI-07: PASSED")
