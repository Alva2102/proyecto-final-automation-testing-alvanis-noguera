# Framework de Automatizacion QA — SauceDemo + ReqRes API

Proyecto final del curso de QA Automation. Framework de testing automatizado construido con Python, Selenium WebDriver y Pytest, aplicando el patron Page Object Model para pruebas de UI y la biblioteca Requests para pruebas de API.

## Tecnologias

- Python 3.11+
- Pytest
- Selenium WebDriver 4
- webdriver-manager
- pytest-html
- Requests

## Estructura del proyecto

```
proyecto-final/
├── pages/
│   ├── login_page.py        # Page Object de la pagina de login
│   ├── inventory_page.py    # Page Object del catalogo con filtros
│   ├── cart_page.py         # Page Object del carrito de compras
│   └── checkout_page.py     # Page Object del proceso de checkout
├── tests/
│   ├── test_login.py        # TC-UI-01 a 04: login positivo, negativo y parametrizado
│   ├── test_navegacion.py   # TC-UI-05 a 07: catalogo, filtros de precio y nombre
│   ├── test_carrito_checkout.py  # TC-UI-08 a 10: carrito y flujo completo de compra
│   └── test_api.py          # TC-API-01 a 04: GET, POST, DELETE y encadenamiento
├── utils/
│   └── helpers.py           # Funciones reutilizables y sistema de logging
├── data/
│   ├── usuarios.json        # Datos de prueba para parametrizacion del login
│   └── checkout_datos.json  # Datos de prueba para parametrizacion del checkout
├── reports/                 # Reporte HTML y log de ejecucion generados al correr tests
├── screenshots/             # Capturas automaticas con fecha/hora cuando un test falla
├── conftest.py              # Fixture del driver y hook de screenshots en fallos
├── pytest.ini               # Configuracion base de Pytest
├── requirements.txt         # Dependencias del proyecto
└── README.md
```

## Patron Page Object Model

El proyecto implementa Page Object Model (POM), un patron de diseno que:
- Crea una clase Python por cada pagina del sitio
- Centraliza los selectores CSS/XPath en cada clase
- Expone metodos que representan acciones del usuario en esa pagina
- Separa completamente la logica de los tests de la interaccion con el navegador
- Si cambia un selector, solo se modifica en un lugar (la clase de la pagina)

## Instalacion

1. Clonar el repositorio:

```bash
git clone https://github.com/Alva2102/proyecto-final-automation-testing-alvanis-noguera.git
cd proyecto-final-automation-testing-alvanis-noguera
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecucion

Correr todos los tests con reporte HTML:

```bash
python -m pytest tests/ -v --html=reports/report.html --self-contained-html
```

Correr solo los tests de UI:

```bash
python -m pytest tests/test_login.py tests/test_navegacion.py tests/test_carrito_checkout.py -v
```

Correr solo los tests de API:

```bash
python -m pytest tests/test_api.py -v
```

## Tests automatizados

### Tests de UI (Selenium WebDriver) — saucedemo.com

| ID | Test | Descripcion | Tipo |
|----|------|-------------|------|
| TC-UI-01 | `test_login_exitoso` | Login valido, valida URL /inventory.html y titulo | Positivo |
| TC-UI-02 | `test_login_usuario_bloqueado` | Usuario bloqueado no puede acceder | Negativo |
| TC-UI-03 | `test_login_credenciales_invalidas` | Credenciales incorrectas muestran error | Negativo |
| TC-UI-04 | `test_login_parametrizado` | Login con multiples datos desde JSON externo | Parametrizado |
| TC-UI-05 | `test_navegacion_catalogo_completo` | Catalogo con 6 productos, menu, filtro, nombre y precio | Positivo |
| TC-UI-06 | `test_navegacion_filtro_precio_menor_a_mayor` | Filtro ordena productos de menor a mayor precio | Positivo |
| TC-UI-07 | `test_navegacion_filtro_nombre_z_a` | Filtro ordena productos de Z a A por nombre | Positivo |
| TC-UI-08 | `test_agregar_producto_al_carrito` | Agrega producto, verifica badge y presencia en carrito | Positivo |
| TC-UI-09 | `test_checkout_flujo_completo` | Flujo completo: carrito → checkout → confirmacion | Positivo |
| TC-UI-10 | `test_checkout_parametrizado` | Checkout con datos validos e invalidos desde JSON | Parametrizado |

### Tests de API (Requests) — reqres.in

| ID | Test | Metodo | Descripcion |
|----|------|--------|-------------|
| TC-API-01 | `test_api_get_lista_usuarios` | GET | Lista de usuarios con validacion de estructura |
| TC-API-02 | `test_api_post_crear_usuario` | POST | Crear usuario y validar respuesta 201 |
| TC-API-03 | `test_api_delete_usuario` | DELETE | Eliminar usuario y validar respuesta 204 |
| TC-API-04 | `test_api_encadenamiento_crear_y_obtener` | POST + GET | Encadenamiento de peticiones |

## Como interpretar los reportes

Al ejecutar los tests se generan dos archivos en `reports/`:

- `report.html`: Reporte visual con el resultado de cada test, duracion y screenshots en fallos. Abrir en el navegador.
- `ejecucion.log`: Log detallado con timestamp de cada paso ejecutado durante los tests.

Los screenshots de fallos se guardan en `screenshots/` con el formato:
`YYYYMMDD_HHMMSS_FAIL_nombre_del_test.png`

## Datos de prueba externos

El proyecto usa archivos JSON en `data/` para parametrizar los tests:

- `usuarios.json`: 3 conjuntos de credenciales (valido, bloqueado, invalido)
- `checkout_datos.json`: 2 conjuntos de datos de envio (valido, con nombre vacio)

## Credenciales de prueba

El sitio saucedemo.com provee usuarios publicos para testing:

| Usuario | Password | Comportamiento esperado |
|---------|----------|------------------------|
| standard_user | secret_sauce | Login exitoso |
| locked_out_user | secret_sauce | Error: usuario bloqueado |

## API de prueba

Se utiliza ReqRes (https://reqres.in), una API REST publica gratuita que simula operaciones reales sin necesidad de autenticacion.
