"""Pantalla de confirmacion del pedido."""
from playwright.sync_api import Page

from pages.components.encabezado import Encabezado


class CheckoutCompletoPage:
    def __init__(self, page: Page):
        self.encabezado = Encabezado(page)
        self.mensaje_confirmacion = page.get_by_test_id("complete-header")
