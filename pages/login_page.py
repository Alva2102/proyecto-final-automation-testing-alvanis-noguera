from selenium.webdriver.common.by import By
from utils.helpers import fill_text, click_element, wait_for_element, logger


class LoginPage:
    """
    Page Object de la pagina de login de saucedemo.com.

    El patron Page Object Model separa la logica de interaccion con
    la pagina de la logica de los tests. Cada metodo representa
    una accion que el usuario puede realizar en esta pagina.
    """

    # Selectores de los elementos de la pagina de login
    CAMPO_USUARIO  = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN    = (By.ID, "login-button")
    MENSAJE_ERROR  = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver

    def ingresar_usuario(self, usuario):
        """Escribe el nombre de usuario en el campo correspondiente."""
        logger.info(f"Ingresando usuario: {usuario}")
        fill_text(self.driver, self.CAMPO_USUARIO, usuario)

    def ingresar_password(self, password):
        """Escribe la contrasena en el campo correspondiente."""
        logger.info("Ingresando password")
        fill_text(self.driver, self.CAMPO_PASSWORD, password)

    def hacer_clic_login(self):
        """Hace clic en el boton de login."""
        logger.info("Haciendo clic en boton login")
        click_element(self.driver, self.BOTON_LOGIN)

    def login(self, usuario, password):
        """
        Realiza el flujo completo de login.
        Combina los tres pasos en un solo metodo para simplificar los tests.
        """
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.hacer_clic_login()

    def obtener_mensaje_error(self):
        """Retorna el texto del mensaje de error si existe."""
        elemento = wait_for_element(self.driver, self.MENSAJE_ERROR)
        return elemento.text

    def error_visible(self):
        """Retorna True si hay un mensaje de error visible en la pagina."""
        try:
            wait_for_element(self.driver, self.MENSAJE_ERROR, timeout=5)
            return True
        except Exception:
            return False
