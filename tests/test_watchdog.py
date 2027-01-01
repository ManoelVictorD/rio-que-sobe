import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))

from rio_sobe import WATCHDOG_TIMEOUT_S, WatchdogSimulado, deve_alimentar_watchdog

RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestWatchdog(unittest.TestCase):
    def test_timeout_declarado(self):
        self.assertEqual(WATCHDOG_TIMEOUT_S, 15)
        firmware = (RAIZ / "firmware" / "rio_que_sobe.ino").read_text(encoding="utf-8")
        self.assertIn("WATCHDOG_TIMEOUT_MS = 15000", firmware)
        self.assertIn("esp_task_wdt_init", firmware)
        self.assertIn("esp_task_wdt_add", firmware)

    def test_alimenta_so_com_saude_provada(self):
        self.assertTrue(deve_alimentar_watchdog(True, True, True))
        for sinais in [(False, True, True), (True, False, True), (True, True, False)]:
            self.assertFalse(deve_alimentar_watchdog(*sinais), sinais)

    def test_travamento_reinicia_no_timeout(self):
        watchdog = WatchdogSimulado()
        self.assertFalse(watchdog.avancar(14, saude_provada=False))
        self.assertTrue(watchdog.avancar(1, saude_provada=False))
        self.assertEqual(watchdog.reinicios, 1)

    def test_saude_continua_nunca_reinicia(self):
        watchdog = WatchdogSimulado()
        for _ in range(120):
            self.assertFalse(watchdog.avancar(1, saude_provada=True))
        self.assertEqual(watchdog.reinicios, 0)

    def test_firmware_nao_alimenta_em_leitura_invalida(self):
        firmware = (RAIZ / "firmware" / "rio_que_sobe.ino").read_text(encoding="utf-8")
        self.assertIn("leitura invalida: watchdog nao alimentado", firmware)
        # O alimento fica atras da saude provada, nunca solto no loop.
        self.assertIn("if (saudeProvada", firmware)
        self.assertEqual(firmware.count("esp_task_wdt_reset()"), 1)
        self.assertNotIn("delay(60000)", firmware)


if __name__ == "__main__":
    unittest.main()
