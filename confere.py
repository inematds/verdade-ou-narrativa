#!/usr/bin/env python3
"""confere.py — confere uma página feita com o modelo do kit verdade-ou-narrativa.

Uso:  python3 confere.py <pagina.html> [outra.html ...]
Sai 0 quando está tudo certo; sai 1 e diz o que falta quando não está.

O que confere (o método está em metodo.md):
  - o bloco <script id="dados"> existe e é JSON válido;
  - assunto, origem, data e "em uma frase" foram preenchidos (nada de texto do modelo sobrando);
  - de 1 a 12 afirmações, cada uma com texto, selo válido e "porque";
  - todo selo, menos "nao-conferido", tem fonte com nome e link http(s);
  - nenhuma fonte é o link de exemplo do modelo.
Não confere se a fonte diz mesmo aquilo: isso é com você (clique e leia).
"""
import json
import re
import sys
from pathlib import Path

SELOS = {"comprovado", "teoria", "narrativa", "nao-conferido"}
SOBRAS = ("ESCREVA O ASSUNTO", "AAAA-MM-DD", "A afirmação, com as suas palavras", "exemplo.org",
          "O que no assunto é verdade e o que é narrativa.", "de onde veio: vídeo, post")
BLOCO = re.compile(r'<script\s+type="application/json"\s+id="dados"\s*>(.*?)</script>', re.S)


def problemas(html):
    m = BLOCO.search(html)
    if not m:
        return ['não achei o bloco <script id="dados"> (a página saiu do modelo?)']
    try:
        d = json.loads(m.group(1))
    except json.JSONDecodeError as e:
        return [f"o bloco de dados não é JSON válido: {e}"]
    erros = []
    bruto = m.group(1)
    for s in SOBRAS:
        if s in bruto:
            erros.append(f'sobrou texto do modelo: "{s}"')
    for campo in ("assunto", "origem", "conferido_em", "em_uma_frase"):
        if not str(d.get(campo) or "").strip():
            erros.append(f"falta o campo {campo}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(d.get("conferido_em", ""))) and "AAAA-MM-DD" not in bruto:
        erros.append("conferido_em tem de ser uma data AAAA-MM-DD")
    if d.get("idioma", "pt") not in ("pt", "en", "es"):
        erros.append("idioma tem de ser pt, en ou es")
    afs = d.get("afirmacoes")
    if not isinstance(afs, list) or not afs:
        return erros + ["nenhuma afirmação"]
    if len(afs) > 12:
        erros.append(f"{len(afs)} afirmações: o método pede até 12")
    for i, a in enumerate(afs, 1):
        q = f"afirmação {i}"
        if not str(a.get("texto") or "").strip():
            erros.append(f"{q}: sem texto")
        selo = a.get("selo")
        if selo not in SELOS:
            erros.append(f"{q}: selo '{selo}' não existe (use {', '.join(sorted(SELOS))})")
        if not str(a.get("porque") or "").strip():
            erros.append(f"{q}: sem o porquê")
        f = a.get("fonte")
        if selo in SELOS - {"nao-conferido"}:
            if not isinstance(f, dict) or not str(f.get("nome") or "").strip():
                erros.append(f"{q}: selo '{selo}' sem fonte (sem fonte, o selo é nao-conferido)")
            elif not re.match(r"https?://\S+\.\S+", str(f.get("url") or "")):
                erros.append(f"{q}: a fonte não tem link http(s)")
    return erros


def main(args):
    if not args:
        print(__doc__.strip())
        return 2
    ruim = 0
    for nome in args:
        p = Path(nome)
        if not p.is_file():
            print(f"✗ {nome}: arquivo não existe")
            ruim += 1
            continue
        erros = problemas(p.read_text(encoding="utf-8"))
        if erros:
            ruim += 1
            print(f"✗ {nome}")
            for e in erros:
                print(f"  - {e}")
        else:
            d = json.loads(BLOCO.search(p.read_text(encoding="utf-8")).group(1))
            conta = {s: sum(a["selo"] == s for a in d["afirmacoes"]) for s in ("comprovado", "teoria", "narrativa", "nao-conferido")}
            print(f"✓ {nome}: {len(d['afirmacoes'])} afirmações · ✅ {conta['comprovado']} · 🟡 {conta['teoria']} · "
                  f"❌ {conta['narrativa']} · ❔ {conta['nao-conferido']}")
    return 1 if ruim else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
