"""Testes do confere.py. Rode: python3 -m unittest discover -s tests"""
import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import confere  # noqa: E402


def pagina(dados):
    return ('<html><script type="application/json" id="dados">' + json.dumps(dados, ensure_ascii=False) +
            '</script></html>')


def base(**troca):
    d = {"assunto": "Café faz mal ao coração", "origem": "post de rede social", "conferido_em": "2026-12-16",
         "busca_na_internet": True, "em_uma_frase": "Uma parte é verdade, outra é exagero.",
         "afirmacoes": [{"texto": "Café tem cafeína", "selo": "comprovado", "porque": "Medido em laboratório.",
                         "fonte": {"nome": "Órgão de saúde", "url": "https://saude.exemplo.gov/cafe"}}]}
    d.update(troca)
    return d


def af(**troca):
    a = {"texto": "Afirmação", "selo": "comprovado", "porque": "Porque sim.",
         "fonte": {"nome": "Fonte", "url": "https://fonte.org/x"}}
    a.update(troca)
    return a


class Confere(unittest.TestCase):
    def test_exemplo_dez_dimensoes_passa(self):
        html = (RAIZ / "exemplos/dez-dimensoes.html").read_text(encoding="utf-8")
        self.assertEqual(confere.problemas(html), [])

    def test_modelo_em_branco_e_barrado(self):
        erros = confere.problemas((RAIZ / "modelo/pagina.html").read_text(encoding="utf-8"))
        self.assertTrue(any("sobrou texto do modelo" in e for e in erros))

    def test_pagina_certa_passa(self):
        self.assertEqual(confere.problemas(pagina(base())), [])

    def test_selo_sem_fonte_e_barrado(self):
        for selo in ("comprovado", "teoria", "narrativa"):
            erros = confere.problemas(pagina(base(afirmacoes=[af(selo=selo, fonte=None)])))
            self.assertTrue(any("sem fonte" in e for e in erros), selo)

    def test_nao_conferido_sem_fonte_passa(self):
        self.assertEqual(confere.problemas(pagina(base(afirmacoes=[af(selo="nao-conferido", fonte=None)]))), [])

    def test_selo_inventado_e_barrado(self):
        erros = confere.problemas(pagina(base(afirmacoes=[af(selo="talvez")])))
        self.assertTrue(any("não existe" in e for e in erros))

    def test_fonte_sem_link_e_barrada(self):
        erros = confere.problemas(pagina(base(afirmacoes=[af(fonte={"nome": "Um livro", "url": ""})])))
        self.assertTrue(any("link" in e for e in erros))

    def test_sem_porque_e_barrado(self):
        erros = confere.problemas(pagina(base(afirmacoes=[af(porque="")])))
        self.assertTrue(any("porquê" in e for e in erros))

    def test_mais_de_12_e_barrado(self):
        erros = confere.problemas(pagina(base(afirmacoes=[af() for _ in range(13)])))
        self.assertTrue(any("até 12" in e for e in erros))

    def test_json_quebrado_e_barrado(self):
        erros = confere.problemas('<script type="application/json" id="dados">{ quebrado </script>')
        self.assertTrue(any("JSON" in e for e in erros))

    def test_idioma_invalido_e_barrado(self):
        erros = confere.problemas(pagina(base(idioma="fr")))
        self.assertTrue(any("idioma" in e for e in erros))

    def test_sem_bloco_e_barrado(self):
        self.assertTrue(confere.problemas("<html></html>"))


if __name__ == "__main__":
    unittest.main()
