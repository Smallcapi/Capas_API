#!/usr/bin/env python3
"""Gera indice.json: a lista de arquivos que o Capas baixa, com md5 e tamanho.
O Brick compara com o que ja tem e baixa so o que mudou. Rode na raiz do repositorio."""
import hashlib, json, os, time
PASTAS = ["resumos", "boletins", "trofeus_pt", "detonados_pt"]
arqs = {}
for p in PASTAS:
    for raiz, _, nomes in os.walk(p):
        for n in sorted(nomes):
            if n.startswith("."): continue
            c = os.path.join(raiz, n).replace(os.sep, "/")
            d = open(c, "rb").read()
            arqs[c] = {"md5": hashlib.md5(d).hexdigest(), "bytes": len(d)}
ant = {}
if os.path.exists("indice.json"):
    try: ant = json.load(open("indice.json"))
    except Exception: ant = {}
versao = ant.get("versao", 0) + (1 if ant.get("arquivos") != arqs else 0)
json.dump({"versao": versao, "gerado": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "arquivos": arqs},
          open("indice.json", "w"), indent=1, ensure_ascii=False, sort_keys=True)
# versao simples para o Brick (sem precisar ler JSON): caminho md5 bytes
with open("indice.tsv", "w") as f:
    f.write("# versao %d\n" % versao)
    for c, v in sorted(arqs.items()): f.write("%s\t%s\t%d\n" % (c, v["md5"], v["bytes"]))
print("indice: versao %d, %d arquivos" % (versao, len(arqs)))
