"""Componente compartido por las pantallas posteriores al inicio de sesion."""
import logging
from typing import TYPE_CHECKING

from playwright.sync_api import Page

if TYPE_CHECKING:
    from pages.components.carrito_page import CarritoPage

logger = logging.getLogger(__name__)


class Encabezado:
    def __init__(self, page: Page):
        self.page = page
        self.titulo = page.get_by_test_id("title")
        self.contador_carrito = page.get_by_test_id("shopping-cart-badge")
        self.enlace_carrito = page.get_by_test_id("shopping-cart-link")

    def abrir_carrito(self) -> "CarritoPage":
        from pages.components.carrito_page import CarritoPage

        logger.info("Abriendo el carrito.")
        self.enlace_carrito.click()
        return CarritoPage(self.page)
