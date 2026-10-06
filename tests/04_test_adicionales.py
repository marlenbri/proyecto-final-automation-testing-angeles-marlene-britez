from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import captura_error, captura_ok



# Intento de inicio de sesión – Login incorrecto

def test_login_incorrecto():
    try:
        options = Options()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=options)

        driver.get("https://www.saucedemo.com")

        # Credenciales incorrectas
        driver.find_element(By.ID, "user-name").send_keys("marlene")
        driver.find_element(By.ID, "password").send_keys("test")
        driver.find_element(By.ID, "login-button").click()

        # Espera el mensaje de error
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
        )

        mensaje = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
        assert "Epic sadface" in mensaje

        captura_ok(driver, "login_incorrecto_ok")

    except Exception as e:
        captura_error(driver, "login_incorrecto_error")
        raise e

    finally:
        driver.quit()



# Validar que no permita iniciar sesión sin contraseña

def test_login_sin_password():
    try:
        options = Options()
        options.add_argument('--start-maximized')
        driver = webdriver.Chrome(options=options)

        driver.get("https://www.saucedemo.com")

        # Ingresar solo usuario
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "login-button").click()

        # Espera el mensaje de error
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
        )

        mensaje = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
        assert "Password is required" in mensaje

        captura_ok(driver, "login_sin_password_ok")

    except Exception as e:
        captura_error(driver, "login_sin_password_error")
        raise e

    finally:
        driver.quit()


# Validar que no permita iniciar sesión sin usuario

def test_login_sin_usuario():
    try:
        options = Options()
        options.add_argument('--start-maximized')
        driver = webdriver.Chrome(options=options)

        driver.get("https://www.saucedemo.com")

        # Ingresar solo contraseña
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        # Espera el mensaje de error
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
        )

        mensaje = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
        assert "Username is required" in mensaje

        captura_ok(driver, "login_sin_usuario_ok")

    except Exception as e:
        captura_error(driver, "login_sin_usuario_error")
        raise e

    finally:
        driver.quit()




