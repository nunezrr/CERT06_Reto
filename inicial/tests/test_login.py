"""Pruebas de inicio de sesion, inventario y compra."""
from decimal import Decimal

import pytest
from playwright.sync_api import Page, expect

from datos import BLOQUEADO, ESTANDAR
from flows.compra_flow import CompraFlow
from pages.login_page import LoginPage


def test_login_exitoso(page: Page, caplog):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    expect(inventario.encabezado.titulo).to_have_text("Products")
    assert "Enviando credenciales de inicio de sesión." in caplog.text
    assert ESTANDAR.clave not in caplog.text


def test_usuario_bloqueado_ve_mensaje(page: Page):
    login = LoginPage(page).abrir().intentar_iniciar_sesion(BLOQUEADO.nombre, BLOQUEADO.clave)

    expect(login.mensaje_error).to_contain_text("this user has been locked out")


def test_agregar_producto_al_carrito(page: Page):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    inventario.agregar_producto("Sauce Labs Backpack")
    expect(inventario.encabezado.contador_carrito).to_have_text("1")

    carrito = inventario.encabezado.abrir_carrito()
    expect(carrito.encabezado.titulo).to_have_text("Your Cart")
    expect(carrito.nombres_productos).to_have_text(["Sauce Labs Backpack"])


def test_ordenar_por_precio(page: Page):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    inventario.ordenar_por_precio_menor_a_mayor()
    expect(inventario.precios).to_have_count(6)
    precios = [Decimal(precio.removeprefix("$")) for precio in inventario.precios.all_text_contents()]
    assert precios == sorted(precios)


def test_compra_completa_con_flujo(page: Page, caplog):
    LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    completo = CompraFlow(page).comprar(["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt"])
    expect(completo.encabezado.titulo).to_have_text("Checkout: Complete!")
    expect(completo.mensaje_confirmacion).to_have_text("Thank you for your order!")
    assert "Agregando producto al carrito: Sauce Labs Backpack" in caplog.text
    assert "Agregando producto al carrito: Sauce Labs Bolt T-Shirt" in caplog.text
    assert "Resumen de la compra: Total: $49.66" in caplog.text
    assert "Finalizando la compra." in caplog.text
    assert ESTANDAR.clave not in caplog.text


def test_compra_sin_productos(page: Page):
    with pytest.raises(ValueError, match="al menos un producto"):
        CompraFlow(page).comprar([])
