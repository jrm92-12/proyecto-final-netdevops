#!/usr/bin/env python3

from src.webex_notificacion import enviar_notificacion

from src.reporte import generar_reporte
"""
Proyecto Final NetDevOps
Modulo de monitoreo de infraestructura de red.
"""


def verificar_dispositivo(nombre, ip, estado):
    """
    Genera la informacion basica del estado de un dispositivo.
    """
    dispositivo = {
        "nombre": nombre,
        "ip": ip,
        "estado": estado
    }

    return dispositivo


def mostrar_estado(dispositivo):
    """
    Muestra en pantalla el estado del dispositivo.
    """
    print("--------------------------------")
    print("MONITOREO DE DISPOSITIVO")
    print("--------------------------------")
    print(f"Nombre : {dispositivo['nombre']}")
    print(f"IP     : {dispositivo['ip']}")
    print(f"Estado : {dispositivo['estado']}")
    print("--------------------------------")


def main():
    router = verificar_dispositivo(
        "CSR1000v",
        "192.168.56.101",
        "ACTIVO"
    )

    mostrar_estado(router)

    ruta_reporte = generar_reporte(router)
    print(f"Reporte generado en: {ruta_reporte}")

    mensaje = (
        "Proyecto Final NetDevOps\n"
        f"Dispositivo: {router['nombre']}\n"
        f"IP: {router['ip']}\n"
        f"Estado: {router['estado']}\n"
        "Reporte generado correctamente."
    )

    resultado = enviar_notificacion(mensaje)

    if resultado["ok"]:
        print("Notificacion Webex enviada correctamente.")
    else:
        print(f"Webex: {resultado['error']}")


if __name__ == "__main__":
    main()
