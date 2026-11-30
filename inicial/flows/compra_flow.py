"""Flujo de compra desde una sesion iniciada en el inventario."""
from collections.abc import Sequence
import logging

from playwright.sync_api import Page

from datos import COMPRADOR, Comprador
from pages.components.checkout_completo_page import CheckoutCompletoPage
from pages.components.inventario_page import InventarioPage

logger = logging.getLogger(__name__)


class CompraFlow:
    def __init__(self, page: Page, comprador: Comprador = COMPRADOR):
        self.page = page
        self.comprador = comprador

    def comprar(self, productos: Sequence[str]) -> CheckoutCompletoPage:
        if not productos:
            logger.warning("No se puede iniciar una compra sin productos.")
            raise ValueError("La compra debe contener al menos un producto.")

        inventario = InventarioPage(self.page)
        for producto in productos:
            inventario.agregar_producto(producto)
        carrito = inventario.encabezado.abrir_carrito()
        datos = carrito.iniciar_checkout()
        resumen = datos.completar_datos(self.comprador)
        return resumen.finalizar_compra()
