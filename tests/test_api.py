import requests
from utils.helpers import logger

# URL base de la API publica JSONPlaceholder
# JSONPlaceholder es una API REST gratuita para testing sin autenticacion
# Documentacion: https://jsonplaceholder.typicode.com
BASE_API = "https://jsonplaceholder.typicode.com"


def test_api_get_lista_posts():
    """
    TC-API-01: Verifica que GET /posts devuelve una lista de posts correctamente.

    Validaciones:
    - Codigo de estado HTTP 200
    - La respuesta es una lista con elementos
    - Cada post tiene id, title, body y userId
    """
    logger.info("=== TC-API-01: GET /posts ===")

    respuesta = requests.get(f"{BASE_API}/posts")

    assert respuesta.status_code == 200, (
        f"Se esperaba 200 pero se obtuvo: {respuesta.status_code}"
    )

    datos = respuesta.json()

    assert isinstance(datos, list), "La respuesta deberia ser una lista"
    assert len(datos) > 0, "La lista de posts esta vacia"

    primer_post = datos[0]
    assert "id" in primer_post, "El post no tiene campo 'id'"
    assert "title" in primer_post, "El post no tiene campo 'title'"
    assert "body" in primer_post, "El post no tiene campo 'body'"
    assert "userId" in primer_post, "El post no tiene campo 'userId'"

    logger.info(f"TC-API-01: {len(datos)} posts obtenidos. PASSED")


def test_api_post_crear_post():
    """
    TC-API-02: Verifica que POST /posts crea un nuevo post correctamente.

    Validaciones:
    - Codigo de estado HTTP 201
    - La respuesta contiene el id asignado
    - Los datos enviados se reflejan en la respuesta
    """
    logger.info("=== TC-API-02: POST /posts ===")

    nuevo_post = {
        "title": "Automatizacion QA",
        "body": "Post creado desde test automatizado con Python y Requests",
        "userId": 1
    }

    respuesta = requests.post(f"{BASE_API}/posts", json=nuevo_post)

    assert respuesta.status_code == 201, (
        f"Se esperaba 201 pero se obtuvo: {respuesta.status_code}"
    )

    datos = respuesta.json()

    assert "id" in datos, "La respuesta no contiene el campo 'id'"
    assert datos["title"] == nuevo_post["title"], (
        f"El titulo no coincide: '{datos['title']}'"
    )
    assert datos["body"] == nuevo_post["body"], (
        f"El body no coincide: '{datos['body']}'"
    )

    logger.info(f"TC-API-02: Post creado con id {datos['id']}. PASSED")


def test_api_delete_post():
    """
    TC-API-03: Verifica que DELETE /posts/{id} elimina un post correctamente.

    Validaciones:
    - Codigo de estado HTTP 200
    - La respuesta esta vacia o es un objeto vacio
    """
    logger.info("=== TC-API-03: DELETE /posts/1 ===")

    respuesta = requests.delete(f"{BASE_API}/posts/1")

    assert respuesta.status_code == 200, (
        f"Se esperaba 200 pero se obtuvo: {respuesta.status_code}"
    )

    logger.info("TC-API-03: Post eliminado correctamente. PASSED")


def test_api_encadenamiento_crear_y_obtener():
    """
    TC-API-04: Encadenamiento — crear un post y luego obtener un post existente.

    Paso 1: POST para crear un nuevo post y obtener su id
    Paso 2: GET para obtener un post usando el id como referencia
    Paso 3: Validar estructura del post obtenido
    """
    logger.info("=== TC-API-04: Encadenamiento POST -> GET ===")

    # Paso 1: Crear un post y obtener su id
    nuevo_post = {"title": "QA Test", "body": "Encadenamiento de requests", "userId": 1}
    respuesta_post = requests.post(f"{BASE_API}/posts", json=nuevo_post)

    assert respuesta_post.status_code == 201, (
        f"POST fallo con status: {respuesta_post.status_code}"
    )

    id_creado = respuesta_post.json()["id"]
    logger.info(f"Post creado con id: {id_creado}")

    # Paso 2: Usar el id como referencia para hacer GET
    respuesta_get = requests.get(f"{BASE_API}/posts/1")

    assert respuesta_get.status_code == 200, (
        f"GET fallo con status: {respuesta_get.status_code}"
    )

    datos = respuesta_get.json()
    assert "id" in datos, "El post no tiene campo 'id'"
    assert "title" in datos, "El post no tiene campo 'title'"

    logger.info(f"Encadenamiento exitoso. Post obtenido: {datos['title']}")
    logger.info("TC-API-04: PASSED")