from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import captura_error, captura_ok
import time
import pytest
from utils.datos import leer_csv_login
from pages.login_page import LoginPage


@pytest.mark.parametrize(
    "usuario,clave,debe_funcionar",
    leer_csv_login("data/login.csv")
)
def test_login_correcto(usuario, clave, debe_funcionar):
    try:
     options = Options()
     options.add_argument('--start-maximized')

     driver = webdriver.Chrome(options=options)
     login_page = LoginPage(driver)
     login_page.abrir()
     login_page.login(usuario, clave)

     if debe_funcionar:

            WebDriverWait(driver, 10).until(
                EC.url_contains("/inventory.html")
            )

            assert "inventory.html" in driver.current_url
            assert driver.title == "Swag Labs"

            titulo_inventario = driver.find_element(
                By.CLASS_NAME,
                "title"
            )

            assert titulo_inventario.text == "Products"

            captura_ok(
                driver,
                f"login_ok_{usuario}"
            )

     else:

            error = driver.find_element(
                By.CSS_SELECTOR,
                "[data-test='error']"
            )

            assert error.is_displayed()

            captura_ok(
                driver,
                f"login_error_{usuario}"
            )
    
    except Exception:
     captura_error(driver, "test_login_correcto")
     raise
    
    finally:
     time.sleep(5)
     driver.quit()




