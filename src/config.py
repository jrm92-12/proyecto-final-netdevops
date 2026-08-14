import os
from dotenv import load_dotenv

load_dotenv()


CISCO_HOST = os.getenv("CISCO_HOST")
CISCO_USER = os.getenv("CISCO_USER")
CISCO_PASSWORD = os.getenv("CISCO_PASSWORD")
CISCO_RESTCONF_PORT = os.getenv("CISCO_RESTCONF_PORT", "443")
CISCO_NETCONF_PORT = os.getenv("CISCO_NETCONF_PORT", "830")

WEBEX_TOKEN = os.getenv("WEBEX_TOKEN")
WEBEX_ROOM_ID = os.getenv("WEBEX_ROOM_ID")


def mostrar_configuracion_segura():
    print("Configuracion cargada:")
    print(f"Host Cisco: {CISCO_HOST}")
    print(f"Usuario Cisco: {CISCO_USER}")
    print(f"Puerto RESTCONF: {CISCO_RESTCONF_PORT}")
    print(f"Puerto NETCONF: {CISCO_NETCONF_PORT}")

    if CISCO_PASSWORD:
        print("Password Cisco: ********")
    else:
        print("Password Cisco: NO CONFIGURADO")