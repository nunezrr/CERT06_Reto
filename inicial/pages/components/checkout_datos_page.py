"""Pantalla de datos del comprador."""
import logging

from playwright.sync_api import Page

from datos import Comprador
from pages.components.checkout_resumen_page import CheckoutResumenPage
from pages.components.encabezado import Encabezado

logger = logging.getLogger(__name__)


class CheckoutDatosPage:
    def __init__(self, page: Page):
        self.page = page
        self.encabezado = Encabezado(page)
        self.nombre = page.get_by_test_id("firstName")
        self.apellido = page.get_by_test_id("lastName")
        self.codigo_postal = page.get_by_test_id("postalCode")
        self.boton_continuar = page.get_by_test_id("continue")

    def completar_datos(self, comprador: Comprador) -> CheckoutResumenPage:
        logger.info("Completando los datos del comprador.")
        self.nombre.fill(comprador.nombre)
        self.apellido.fill(comprador.apellido)
        self.codigo_postal.fill(comprador.codigo_postal)
        self.boton_continuar.click()
        return CheckoutResumenPage(self.page)
