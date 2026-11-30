"""Pantalla de productos."""
import logging

from playwright.sync_api import Page

from pages.components.encabezado import Encabezado

logger = logging.getLogger(__name__)


class InventarioPage:
    def __init__(self, page: Page):
        self.page = page
        self.encabezado = Encabezado(page)
        self.productos = page.get_by_test_id("inventory-item")
        self.precios = page.get_by_test_id("inventory-item-price")
        self.orden = page.get_by_test_id("product-sort-container")

    def agregar_producto(self, nombre: str) -> "InventarioPage":
        logger.info("Agregando producto al carrito: %s", nombre)
        producto = self.productos.filter(has=self.page.get_by_text(nombre, exact=True))
        producto.get_by_role("button", name="Add to cart").click()
        return self

    def ordenar_por_precio_menor_a_mayor(self) -> "InventarioPage":
        logger.info("Ordenando productos por precio de menor a mayor.")
        self.orden.select_option("lohi")
        return self
