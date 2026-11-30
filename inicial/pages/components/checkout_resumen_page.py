"""Pantalla de resumen del pedido."""
import logging

from playwright.sync_api import Page

from pages.components.checkout_completo_page import CheckoutCompletoPage
from pages.components.encabezado import Encabezado

logger = logging.getLogger(__name__)


class CheckoutResumenPage:
    def __init__(self, page: Page):
        self.page = page
        self.encabezado = Encabezado(page)
        self.nombres_productos = page.get_by_test_id("inventory-item-name")
        self.total = page.get_by_test_id("total-label")
        self.boton_finalizar = page.get_by_test_id("finish")

    def finalizar_compra(self) -> CheckoutCompletoPage:
        if logger.isEnabledFor(logging.INFO):
            logger.info("Resumen de la compra: %s", self.total.inner_text())
        logger.info("Finalizando la compra.")
        self.boton_finalizar.click()
        return CheckoutCompletoPage(self.page)
