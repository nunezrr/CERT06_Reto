"""Pantalla del carrito."""
import logging

from playwright.sync_api import Page

from pages.components.checkout_datos_page import CheckoutDatosPage
from pages.components.encabezado import Encabezado

logger = logging.getLogger(__name__)


class CarritoPage:
    def __init__(self, page: Page):
        self.page = page
        self.encabezado = Encabezado(page)
        self.nombres_productos = page.get_by_test_id("inventory-item-name")
        self.boton_checkout = page.get_by_test_id("checkout")

    def iniciar_checkout(self) -> CheckoutDatosPage:
        logger.info("Iniciando el checkout.")
        self.boton_checkout.click()
        return CheckoutDatosPage(self.page)
