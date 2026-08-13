import unittest
from src.monitor_red import verificar_dispositivo


class TestMonitorRed(unittest.TestCase):

    def test_verificar_dispositivo_activo(self):
        dispositivo = verificar_dispositivo(
            "CSR1000v",
            "192.168.56.101",
            "ACTIVO"
        )

        self.assertEqual(dispositivo["nombre"], "CSR1000v")
        self.assertEqual(dispositivo["ip"], "192.168.56.101")
        self.assertEqual(dispositivo["estado"], "ACTIVO")

    def test_verificar_dispositivo_inactivo(self):
        dispositivo = verificar_dispositivo(
            "Router-Sucursal",
            "192.168.56.102",
            "INACTIVO"
        )

        self.assertEqual(dispositivo["estado"], "INACTIVO")


if __name__ == "__main__":
    unittest.main()