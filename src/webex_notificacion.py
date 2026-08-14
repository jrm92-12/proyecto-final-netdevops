import requests

from src.config import WEBEX_TOKEN, WEBEX_ROOM_ID


WEBEX_API_URL = "https://webexapis.com/v1/messages"


def enviar_notificacion(mensaje):
    """
    Envia una notificacion mediante Cisco Webex API.
    """

    if not WEBEX_TOKEN or WEBEX_TOKEN == "COLOCAR_TOKEN_AQUI":
        return {
            "ok": False,
            "error": "WEBEX_TOKEN no configurado"
        }

    if not WEBEX_ROOM_ID or WEBEX_ROOM_ID == "COLOCAR_ROOM_ID_AQUI":
        return {
            "ok": False,
            "error": "WEBEX_ROOM_ID no configurado"
        }

    headers = {
        "Authorization": f"Bearer {WEBEX_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "roomId": WEBEX_ROOM_ID,
        "text": mensaje
    }

    try:
        respuesta = requests.post(
            WEBEX_API_URL,
            headers=headers,
            json=payload,
            timeout=10
        )

        respuesta.raise_for_status()

        return {
            "ok": True,
            "status_code": respuesta.status_code,
            "respuesta": respuesta.json()
        }

    except requests.exceptions.RequestException as error:
        return {
            "ok": False,
            "error": str(error)
        }


def main():
    mensaje = (
        "Proyecto NetDevOps - Prueba de integracion con Cisco Webex."
    )

    resultado = enviar_notificacion(mensaje)

    if resultado["ok"]:
        print("Notificacion enviada correctamente a Webex.")
        print(f"HTTP Status: {resultado['status_code']}")
    else:
        print("No fue posible enviar la notificacion.")
        print(f"Detalle: {resultado['error']}")


if __name__ == "__main__":
    main()