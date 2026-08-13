import json
from datetime import datetime


def generar_reporte(dispositivo, ruta="reports/reporte_red.json"):
    """
    Genera un reporte JSON con informacion del dispositivo.
    """

    reporte = {
        "fecha_generacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "dispositivo": dispositivo
    }

    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(reporte, archivo, indent=4, ensure_ascii=False)

    return ruta