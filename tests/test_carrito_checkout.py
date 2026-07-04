import json
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.helpers import logger

# Credenciales validas
USUARIO  = "standard_user"
PASSWORD = "secret_sauce"


def cargar_datos_checkout():
    """Carga los datos de prueba del checkout desde el archivo JSON externo."""
    with open("data/checkout_datos.json", encoding="utf-8") as f:
        return json.load(f)


def test_agregar_producto_al_carrito(driver):
    """
    TC-UI-08: Verifica que un producto se agrega correctamente al carrito.

    Pasos:
    1. Hacer login
    2. Agregar el Backpack al carrito
    3. Verificar que el badge del carrito muestra '1'
    4. Navegar al carrito
    5. Verificar que el producto aparece en el carrito
    """
    logger.info("=== TC-UI-08: Agregar producto al carrito ===")

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    login_page.login(USUARIO, PASSWORD)
    inventory_page.obtener_titulo()

    # Agregamos el primer producto
    inventory_page.agregar_backpack()

    # Verificamos que el badge del carrito muestra '1'
    badge = inventory_page.obtener_badge_carrito()
    assert badge == "1", f"El badge deberia ser '1' pero es: '{badge}'"

    # Navegamos al carrito y verificamos el producto
    inventory_page.ir_al_carrito()
    assert cart_page.primer_item_visible(), "No se encontro el producto en el carrito"

    logger.info("TC-UI-08: PASSED")


def test_checkout_flujo_completo(driver):
    """
    TC-UI-09: Verifica el flujo completo de compra desde el carrito hasta la confirmacion.

    Pasos:
    1. Hacer login
    2. Agregar un producto al carrito
    3. Ir al carrito
    4. Iniciar el checkout
    5. Completar los datos de envio
    6. Verificar el resumen de la orden
    7. Confirmar la compra
    8. Verificar el mensaje de confirmacion
    """
    logger.info("=== TC-UI-09: Checkout flujo completo ===")

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    # Login y agregar producto
    login_page.login(USUARIO, PASSWORD)
    inventory_page.obtener_titulo()
    inventory_page.agregar_backpack()
    inventory_page.ir_al_carrito()

    # Verificamos que estamos en el carrito antes de continuar
    assert cart_page.primer_item_visible(), "El producto no esta en el carrito"

    # Iniciamos el checkout
    cart_page.ir_a_checkout()

    # Completamos los datos de envio (paso 1)
    checkout_page.completar_informacion("Alvanis", "Noguera", "1425")
    checkout_page.continuar()

    # Verificamos el resumen (paso 2)
    titulo = checkout_page.obtener_titulo()
    assert titulo == "Checkout: Overview", f"Titulo incorrecto en resumen: '{titulo}'"

    # Verificamos que hay un total visible
    total = checkout_page.obtener_total()
    assert "Total" in total, f"No se encontro el total en el resumen: '{total}'"
    logger.info(f"Total de la orden: {total}")

    # Confirmamos la compra
    checkout_page.finalizar()

    # Verificamos el mensaje de confirmacion
    confirmacion = checkout_page.obtener_confirmacion()
    assert "Thank you" in confirmacion, (
        f"No aparecio el mensaje de confirmacion: '{confirmacion}'"
    )

    logger.info("TC-UI-09: PASSED")


@pytest.mark.parametrize("datos", cargar_datos_checkout())
def test_checkout_parametrizado(driver, datos):
    """
    TC-UI-10: Checkout parametrizado con datos validos e invalidos.

    Lee los datos desde data/checkout_datos.json y valida que:
    - Con datos validos se puede continuar al resumen
    - Con datos invalidos (nombre vacio) aparece un error
    """
    logger.info(f"=== TC-UI-10 parametrizado: {datos['descripcion']} ===")

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    # Preparamos el carrito
    login_page.login(USUARIO, PASSWORD)
    inventory_page.obtener_titulo()
    inventory_page.agregar_backpack()
    inventory_page.ir_al_carrito()
    cart_page.ir_a_checkout()

    # Completamos el formulario con los datos del JSON
    checkout_page.completar_informacion(
        datos["nombre"],
        datos["apellido"],
        datos["codigo_postal"]
    )
    checkout_page.continuar()

    if datos["esperado"] == "exitoso":
        # Con datos validos esperamos llegar al resumen
        titulo = checkout_page.obtener_titulo()
        assert titulo == "Checkout: Overview", (
            f"No llegamos al resumen con datos validos: '{titulo}'"
        )
        logger.info("Checkout con datos validos: llego al resumen correctamente")

    else:
        # Con datos invalidos esperamos un mensaje de error
        assert checkout_page.error_visible(), (
            "Se esperaba un error pero no aparecio"
        )
        logger.info(f"Error mostrado correctamente para: {datos['descripcion']}")

    logger.info(f"TC-UI-10 ({datos['descripcion']}): PASSED")
