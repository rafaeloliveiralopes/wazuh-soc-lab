import unittest
from scripts.triagem import resumir


class TestTriagem(unittest.TestCase):
    def test_prioridade_e_contagem(self):
        with open("tests/sinteticos.jsonl", encoding="utf-8") as arquivo:
            resultado = resumir(arquivo)
        self.assertEqual([(x["nivel"], x["eventos"]) for x in resultado],
                         [(7, 1), (5, 2)])

    def test_entrada_invalida(self):
        for linha in ("{}", "invalido", "null"):
            with self.assertRaisesRegex(ValueError, "linha 2"):
                resumir(["\n", linha])

    def test_vazio(self):
        self.assertEqual(resumir([]), [])
