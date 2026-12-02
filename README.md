# Proyecto Final Automation Testing – Angeles Marlene Britez

## Propósito del proyecto
Este proyecto automatiza pruebas funcionales del sitio Sauce demo utilizando Python y Selenium.  
El objetivo es validar el correcto funcionamiento de las principales funcionalidades de la aplicación:
- Inicio de sesión: 01_test_login
- Catálogo de productos: 02_test_catalogo
- Interacción con el carrito: 03_test_carrito

La automatización permite detectar errores de forma rápida, repetible y confiable.

---


### Tecnologías utilizadas:
- Python 
- Selenium WebDriver  
- ChromeDriver  
- Pytest
- Requests
- Git
- GitHub  
- pytest-html (para reportes HTML)  

---

### Instalación de dependencias
Asegurarse de tener Python instalado.
Luego instalar las dependencias necesarias:
- Instalar Selenium:
```bash
pip install selenium
```
- Instalar Pytest:
```bash
pip install pytest
```
- Instalar pytest-html (para reportes)
```bash
pip install pytest-html
```
- Instalar Requests:
```bash
pip install requests
```

### Ejecución de las pruebas:
#### Ejecutar todos los tests UI
```bash
pytest tests/01_test_login.py tests/02_test_catalogo.py tests/03_test_carrito.py tests/04_test_adicionales.py -v
```
#### Ejecutar todos los tests API:
```bash
pytest tests/api -v
```
#### Generar reporte HTML de los tests UI:
```bash
pytest tests/01_test_login.py tests/02_test_catalogo.py tests/03_test_carrito.py tests/04_test_adicionales.py -v --html=reports/reporte_ui.html
```
#### Generar reporte HTML de los tests API:
```bash
pytest tests/api -v --html=reports/reporte_api.html
```


---

## Estructura del proyecto

```text
proyecto-final-automation-testing-angeles-marlene-britez/

├── data/                  # Datos de prueba externos
│   └── login.csv

├── pages/                 # Implementación del patrón Page Object Model
│   └── login_page.py

├── reports/               # Reportes HTML y capturas
│   ├── reporte.html
│   └── screenshots/
│       └── error.png (ejemplo)

├── tests/                 # Casos de prueba automatizados
│   ├── 01_test_login.py
│   ├── 02_test_catalogo.py
│   ├── 03_test_carrito.py
│   ├── 04_test_adicionales.py
│   └── api/
│       ├── test_get_users.py
│       ├── test_post_user.py
│       └── test_delete_user.py

├── utils/                 # Funciones auxiliares y lectura de datos
│   ├── helpers.py
│   └── datos.py

├── pytest.ini             # Configuración de Pytest

└── .gitignore             # Archivos ignorados por Git
```

### Casos de prueba implementados:
01_test_login.py

Validación del flujo de login correcto:
- Ingreso de usuario y contraseña válidos
- Espera explícita hasta la carga del inventario
- Validación de URL y título
- Captura automática OK
- Captura automática ERROR en caso de fallo

02_test_catalogo.py
Validaciones del catálogo:
- Login mediante helper
- Verificación del título “Products”
- Verificación de productos visibles
- Validación de nombre y precio del primer producto
- Aplicación del filtro Z - A
- Validación del producto resultante
- Agregar producto al carrito y validar actualización
- Captura automática ERROR

03_test_carrito.py
Validaciones del carrito:
- Login mediante helper
- Agregar producto al carrito
- Validación del contador del carrito
- Ingreso al carrito
- Validación del nombre y precio del producto agregado
- Captura automática ERROR

04_test_adicionales.py (Son casos de prueba adicionales)
Se agregaron validaciones extra para ampliar la cobertura del módulo de login:
- Validar que el sistema no permita iniciar sesión con credenciales inválidas.
- Validar que no permita iniciar sesión sin ingresar contraseña.
- Validar que no permita iniciar sesión sin ingresar usuario.


### Helpers utilizados:
login (driver)
Realiza el login reutilizable para todos los tests.

captura_ok(driver, nombre_test)
Genera una captura cuando el test finaliza correctamente.

captura_error(driver, nombre_test)
Genera una captura automática cuando ocurre una excepción.
Las capturas se guardan en: reports/screenshots/

### Parametrización y datos externos
Se implementó parametrización mediante Pytest utilizando datos externos almacenados en un archivo CSV.

Archivo utilizado:
 data/login.csv

La prueba de login se ejecuta automáticamente para múltiples escenarios utilizando:
@pytest.mark.parametrize(...)
Escenarios cubiertos:
- Login exitoso
- Usuario bloqueado
- Credenciales inválidas
- Usuario sin contraseña
- Contraseña sin usuario


La lectura del archivo CSV se realiza mediante la función:
leer_csv_login()
ubicada en:
utils/datos.py

