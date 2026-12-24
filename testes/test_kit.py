import copy
import importlib.util
import json
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
KIT = RAIZ / "kit"
spec = importlib.util.spec_from_file_location("gerar", KIT / "gerar.py")
gerar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gerar)


class Painel(unittest.TestCase):
    def setUp(self):
        self.dados = json.loads((KIT / "dados.json").read_text(encoding="utf-8"))
        self.modelo = (KIT / "modelo.html").read_text(encoding="utf-8")

    def test_painel_publicado_e_reprodutivel(self):
        saida = gerar.montar(self.dados, self.modelo)
        self.assertEqual(saida, (KIT / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(saida.count('<article class="card"'), len(self.dados))

    def test_dados_reproduzem_o_recorte_das_fontes(self):
        esperado = {
            "oit-exposicao": "1 em 4", "oit-exposicao-maxima": "3,3%",
            "ocde-adocao": "20%", "ibge-adocao": "41,9%",
            "qje-prod": "+15%", "oit-renda": "52,6%",
        }
        self.assertEqual({d["id"]: d["valor"] for d in self.dados}, esperado)

    def test_fonte_precisa_ser_https(self):
        self.dados[0]["url"] = "javascript:alert(1)"
        with self.assertRaises(ValueError):
            gerar.validar(self.dados)

    def test_escapa_texto_aparente_no_html(self):
        self.dados[0]["titulo"] = "<script>exemplo</script>"
        self.assertIn("&lt;script&gt;exemplo", gerar.montar(self.dados, self.modelo))

    def test_rejeita_identificador_repetido(self):
        self.dados.append(copy.deepcopy(self.dados[0]))
        with self.assertRaises(ValueError):
            gerar.validar(self.dados)

    def test_rejeita_indicador_sem_limite(self):
        self.dados[0]["limite"] = " "
        with self.assertRaises(ValueError):
            gerar.validar(self.dados)

    def test_folha_esta_disponivel_localmente(self):
        folha = (KIT / "folha.html").read_text(encoding="utf-8")
        self.assertIn('id="classe"', folha)
        self.assertIn('href="folha.html"', gerar.montar(self.dados, self.modelo))
        self.assertIn("window.print()", folha)
