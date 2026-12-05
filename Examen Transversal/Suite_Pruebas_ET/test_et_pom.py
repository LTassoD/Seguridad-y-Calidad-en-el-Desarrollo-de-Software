# -*- coding: utf-8 -*-
"""
Automatización Funcional E2E con Selenium WebDriver + Pytest + Patrón POM
Adaptada a Atlas (CodigoFuenteETA — http://localhost:3351)
Ejecución:
  python -m pytest -v -s test_et_pom.py
"""
import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = os.getenv("ATLAS_ET_FRONT_URL", "http://localhost:3351")


class LoginPage:
    INPUT_USUARIO = (By.ID, "nombre_usuario")
    INPUT_PASSWORD = (By.ID, "password")
    BTN_LOGIN = (By.CSS_SELECTOR, '[data-testid="button-login"]')
    TITULO_LOGIN = (By.CSS_SELECTOR, "h2")

    def __init__(self, driver, timeout=12):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def abrir(self):
        self.driver.get(f"{BASE_URL}/login")
        return self

    def titulo(self):
        return self.wait.until(EC.visibility_of_element_located(self.TITULO_LOGIN)).text

    def iniciar_sesion(self, usuario, password):
        u = self.wait.until(EC.visibility_of_element_located(self.INPUT_USUARIO))
        u.clear(); u.send_keys(usuario)
        p = self.driver.find_element(*self.INPUT_PASSWORD)
        p.clear(); p.send_keys(password)
        self.driver.find_element(*self.BTN_LOGIN).click()


class AtlasAppPage:
    NAV_CLIENTES = (By.CSS_SELECTOR, '[data-testid="link-nav-clientes"]')
    NAV_CONTRATOS = (By.CSS_SELECTOR, '[data-testid="link-nav-contratos"]')
    ENCABEZADO_CLIENTES = (By.XPATH, "//h6[contains(.,'Clientes registrados')]")
    BTN_LOGOUT = (By.CSS_SELECTOR, '[data-testid="button-layout-logout"]')

    def __init__(self, driver, timeout=12):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def texto_menu_clientes(self):
        return self.wait.until(EC.visibility_of_element_located(self.NAV_CLIENTES)).text

    def ir_a_clientes(self):
        self.wait.until(EC.element_to_be_clickable(self.NAV_CLIENTES)).click()
        return self.wait.until(EC.visibility_of_element_located(self.ENCABEZADO_CLIENTES)).text

    def ir_a_contratos(self):
        self.wait.until(EC.element_to_be_clickable(self.NAV_CONTRATOS)).click()
        self.wait.until(EC.url_contains("/contratos"))

    def cerrar_sesion(self):
        self.wait.until(EC.element_to_be_clickable(self.BTN_LOGOUT)).click()


@pytest.fixture(scope="module")
def browser():
    opts = webdriver.ChromeOptions()
    opts.add_argument("--window-size=1366,900")
    driver = webdriver.Chrome(options=opts)
    yield driver
    driver.quit()


def test_et_e2e_01_login(browser):
    lp = LoginPage(browser).abrir()
    assert "Iniciar" in lp.titulo()
    lp.iniciar_sesion("admin", "admin")
    assert "Clientes" in AtlasAppPage(browser).texto_menu_clientes()


def test_et_e2e_02_navegacion_clientes_y_contratos(browser):
    app = AtlasAppPage(browser)
    assert "Clientes registrados" in app.ir_a_clientes()
    app.ir_a_contratos()
    assert "/contratos" in browser.current_url


def test_et_e2e_03_logout(browser):
    app = AtlasAppPage(browser)
    app.cerrar_sesion()
    assert "Iniciar" in LoginPage(browser).titulo()
