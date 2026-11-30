"""Pruebas de integracion contra el servicio publico Restful-Booker."""
from dataclasses import dataclass

import pytest
from playwright.sync_api import Playwright

from api.restful_booker import RestfulBooker

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture
def cliente(playwright: Playwright):
    request = playwright.request.new_context(
        base_url=BASE_URL, extra_http_headers={"Accept": "application/json"}
    )
    try:
        yield RestfulBooker(request)
    finally:
        request.dispose()


@pytest.fixture
def token(cliente: RestfulBooker) -> str:
    # Credenciales de demostracion publicadas por Restful-Booker.
    return cliente.obtener_token("admin", "password123")


@pytest.fixture
def datos_reserva() -> dict[str, object]:
    return {
        "firstname": "Prueba",
        "lastname": "Automatizada",
        "totalprice": 123,
        "depositpaid": True,
        "bookingdates": {"checkin": "2030-01-01", "checkout": "2030-01-02"},
        "additionalneeds": "Breakfast",
    }


@dataclass
class ReservaCreada:
    id: int
    borrada: bool = False


@pytest.fixture
def reserva(cliente: RestfulBooker, token: str, datos_reserva: dict[str, object]):
    response = cliente.crear_reserva(datos_reserva)
    assert response.status == 200, f"Crear reserva: HTTP {response.status}"
    contenido = response.json()
    reserva_id = contenido["bookingid"]
    assert isinstance(reserva_id, int)
    creada = ReservaCreada(reserva_id)
    try:
        yield creada
    finally:
        if not creada.borrada:
            response = cliente.borrar_reserva(creada.id, token)
            assert response.status == 201, f"Limpiar reserva: HTTP {response.status}"


def test_crear_y_consultar_reserva(
    cliente: RestfulBooker, reserva: ReservaCreada, datos_reserva: dict[str, object]
):
    response = cliente.consultar_reserva(reserva.id)
    assert response.status == 200
    assert response.json() == datos_reserva


def test_borrar_reserva(cliente: RestfulBooker, token: str, reserva: ReservaCreada):
    response = cliente.borrar_reserva(reserva.id, token)
    if response.status == 201:
        reserva.borrada = True
    assert response.status == 201
    assert cliente.consultar_reserva(reserva.id).status == 404
