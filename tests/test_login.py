import json
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.helpers import logger


def cargar_usuarios():
    """
    Carga los datos de prueba desde el archivo JSON externo en data/usuarios.json.
    La parametrizacion permite ejecutar el mismo test con distintos conjuntos de datos
    sin duplicar codigo.
    """
    with open("data/usuarios.json", encoding="utf-8") as f:
        return json.load(f)


def test_login_exitoso(driver):
    """
    TC-UI-01: Verifica que un usuario valido puede iniciar sesion correctamente.

    Pasos:
    1. Ingresar credenciales validas usando el Page Object de login
    2. Validar que la URL contiene /inventory.html
    3. Validar que el titulo de la pagina dice 'Products'
    """
    logger.info("=== TC-UI-01: Login exitoso ===")

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.login("standard_user", "secret_sauce")

    # Validamos redireccion a la pagina de inventario
    assert "/inventory.html" in driver.current_url, (
        f"La URL no contiene /inventory.html: {driver.current_url}"
    )

    # Validamos el titulo de la pagina de productos
    assert inventory_page.obtener_titulo() == "Products", (
        f"Titulo incorrecto: '{inventory_page.obtener_titulo()}'"
    )

    logger.info("TC-UI-01: PASSED")


def test_login_usuario_bloqueado(driver):
    """
    TC-UI-02: Escenario negativo — usuario bloqueado no puede iniciar sesion.

    Pasos:
    1. Ingresar credenciales del usuario bloqueado (locked_out_user)
    2. Verificar que aparece mensaje de error
    3. Verificar que el mensaje indica que el usuario esta bloqueado
    4. Verificar que NO se redirige al inventario
    """
    logger.info("=== TC-UI-02: Login usuario bloqueado (escenario negativo) ===")

    login_page = LoginPage(driver)

    login_page.login("locked_out_user", "secret_sauce")

    # Verificamos que aparece el mensaje de error esperado
    assert login_page.error_visible(), "No aparecio el mensaje de error esperado"

    mensaje = login_page.obtener_mensaje_error()
    assert "locked out" in mensaje.lower(), (
        f"El mensaje no menciona usuario bloqueado: '{mensaje}'"
    )

    # Verificamos que NO llegamos al inventario
    assert "/inventory.html" not in driver.current_url, (
        "El usuario bloqueado no deberia poder acceder al inventario"
    )

    logger.info("TC-UI-02: PASSED")


def test_login_credenciales_invalidas(driver):
    """
    TC-UI-03: Escenario negativo — credenciales incorrectas muestran error.

    Pasos:
    1. Ingresar usuario y password que no existen en el sistema
    2. Verificar que aparece mensaje de error
    3. Verificar que no se redirige al inventario
    """
    logger.info("=== TC-UI-03: Login credenciales invalidas (escenario negativo) ===")

    login_page = LoginPage(driver)

    login_page.login("usuario_inexistente", "password_incorrecto")

    # Verificamos que aparece el mensaje de error
    assert login_page.error_visible(), "No aparecio el mensaje de error esperado"

    # Verificamos que no llegamos al inventario
    assert "/inventory.html" not in driver.current_url, (
        "Las credenciales invalidas no deberian permitir acceso"
    )

    logger.info("TC-UI-03: PASSED")


# Parametrizacion con datos externos del archivo JSON
# Esto ejecuta el mismo test para cada entrada del archivo usuarios.json
@pytest.mark.parametrize("datos", cargar_usuarios())
def test_login_parametrizado(driver, datos):
    """
    TC-UI-04: Login parametrizado con multiples conjuntos de datos externos.

    Lee los datos desde data/usuarios.json y ejecuta el test una vez
    por cada entrada, validando el comportamiento esperado para cada caso.
    """
    logger.info(f"=== TC-UI-04 parametrizado: {datos['descripcion']} ===")

    login_page = LoginPage(driver)
    login_page.login(datos["usuario"], datos["password"])

    if datos["esperado"] == "exitoso":
        # Para el usuario valido esperamos llegar al inventario
        assert "/inventory.html" in driver.current_url, (
            f"El usuario valido no llego al inventario: {driver.current_url}"
        )
        logger.info(f"Login exitoso para: {datos['usuario']}")

    else:
        # Para usuarios bloqueados o invalidos esperamos un error
        assert login_page.error_visible(), (
            f"Se esperaba error para '{datos['usuario']}' pero no aparecio"
        )
        logger.info(f"Error mostrado correctamente para: {datos['usuario']}")

    logger.info(f"TC-UI-04 ({datos['descripcion']}): PASSED")
