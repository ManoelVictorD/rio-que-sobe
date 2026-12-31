import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest

from rio_sobe import avaliar


class TestRio(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(avaliar({"nivel_m": 1, "cota_m": 4})["estado"], "normal")

    def test_observacao_e_atencao(self):
        self.assertEqual(avaliar({"nivel_m": 2.8, "cota_m": 4})["estado"], "observação")
        self.assertEqual(avaliar({"nivel_m": 3.4, "cota_m": 4})["estado"], "atenção")

    def test_alerta_na_cota(self):
        r = avaliar({"nivel_m": 4, "cota_m": 4, "nivel_anterior_m": 3.5})
        self.assertEqual(r["estado"], "alerta")
        self.assertIn("Sirene", r["acao"])
        self.assertEqual(r["taxa_subida_m_h"], 0.5)

    def test_subida_rapida_escalona(self):
        r = avaliar({"nivel_m": 3.4, "cota_m": 4, "nivel_anterior_m": 3.0})
        self.assertIn("Sirene", r["acao"])

    def test_invalidos(self):
        self.assertFalse(avaliar({"nivel_m": 1, "cota_m": 0})["ok"])
        self.assertFalse(avaliar({"nivel_m": "x", "cota_m": 4})["ok"])
