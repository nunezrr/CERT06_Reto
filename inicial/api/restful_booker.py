"""Cliente minimo para la API de practica Restful-Booker."""
import logging

from playwright.sync_api import APIRequestContext, APIResponse

logger = logging.getLogger(__name__)


class RestfulBooker:
    def __init__(self, request: APIRequestContext):
        self.request = request

    def obtener_token(self, usuario: str, clave: str) -> str:
        logger.info("Solicitando token de Restful-Booker.")
        response = self.request.post(
            "/auth", data={"username": usuario, "password": clave}
        )
        if not response.ok:
            raise RuntimeError(f"No se pudo obtener el token: HTTP {response.status}.")
        payload = response.json()
        if not isinstance(payload, dict):
            raise RuntimeError("La autenticación devolvió una respuesta inesperada.")
        token = payload.get("token")
        if not isinstance(token, str) or not token:
            raise RuntimeError("La autenticación no devolvió un token válido.")
        return token

    def crear_reserva(self, datos: dict[str, object]) -> APIResponse:
        logger.info("Creando una reserva de prueba.")
        return self.request.post("/booking", data=datos)

    def consultar_reserva(self, reserva_id: int) -> APIResponse:
        logger.info("Consultando la reserva %s.", reserva_id)
        return self.request.get(f"/booking/{reserva_id}")

    def borrar_reserva(self, reserva_id: int, token: str) -> APIResponse:
        logger.info("Borrando la reserva %s.", reserva_id)
        return self.request.delete(
            f"/booking/{reserva_id}", headers={"Cookie": f"token={token}"}
        )
