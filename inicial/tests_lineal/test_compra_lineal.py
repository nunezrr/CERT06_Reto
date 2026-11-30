"""Compra completa con validacion del resumen antes de confirmar."""
from playwright.sync_api import Page, expect

from datos import COMPRADOR, ESTANDAR
from pages.login_page import LoginPage


def test_compra_lineal(page: Page):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    inventario.agregar_producto("Sauce Labs Backpack")
    inventario.agregar_producto("Sauce Labs Bolt T-Shirt")
    carrito = inventario.encabezado.abrir_carrito()
    expect(carrito.nombres_productos).to_have_text(
        ["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt"]
    )
    resumen = carrito.iniciar_checkout().completar_datos(COMPRADOR)
    expect(resumen.total).to_have_text("Total: $49.66")
    completo = resumen.finalizar_compra()
    expect(completo.mensaje_confirmacion).to_have_text("Thank you for your order!")
