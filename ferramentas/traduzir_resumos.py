#!/usr/bin/env python3
"""traduzir_resumos.py - traduz em lote os resumos da base do Capas (ingles -> portugues do Brasil), offline.

Usa um modelo do Argos Translate (formato CTranslate2 + SentencePiece), o mesmo que depois pode rodar no Brick.
Entrada:  pasta com desc/<TAG>.tsv.gz   (chave<TAB>resumo em ingles)
Saida:    pasta desc_pt/<TAG>.tsv.gz    (chave<TAB>resumo em portugues)
Uso: traduzir_resumos.py <modelo.argosmodel ou pasta> <pasta base> [TAG ...]
O que ja foi traduzido e guardado (desc_pt) nao e traduzido de novo.
"""
import gzip, os, re, sys, time, zipfile, tempfile

import ctranslate2
import sentencepiece as spm


def abrir_modelo(caminho):
    if os.path.isdir(caminho):
        raiz = caminho
    else:   # .argosmodel e um zip: pacote/model + pacote/sentencepiece.model
        destino = tempfile.mkdtemp(prefix="argos-")
        with zipfile.ZipFile(caminho) as z:
            z.extractall(destino)
        raiz = destino
    for d, _, arqs in os.walk(raiz):
        if "model.bin" in arqs:
            modelo = d
        if "sentencepiece.model" in arqs:
            sp = os.path.join(d, "sentencepiece.model")
    tradutor = ctranslate2.Translator(modelo, device="cpu", inter_threads=1, intra_threads=os.cpu_count() or 2, compute_type="int8")
    return tradutor, spm.SentencePieceProcessor(model_file=sp)


FRASE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])")


def frases(texto):
    texto = re.sub(r"\s+", " ", texto).strip()
    if not texto:
        return []
    return [f for f in FRASE.split(texto) if f.strip()]


def traduzir_lote(tradutor, sp, lista, tam=48):
    saida = []
    for i in range(0, len(lista), tam):
        pedaco = lista[i:i + tam]
        tokens = [sp.encode(f, out_type=str) for f in pedaco]
        res = tradutor.translate_batch(tokens, beam_size=2, max_decoding_length=256)
        saida += [re.sub(r"\s+", " ", "".join(r.hypotheses[0]).replace("\u2581", " ").replace("⁇", "")).strip() for r in res]
    return saida


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    tradutor, sp = abrir_modelo(sys.argv[1])
    base = sys.argv[2]
    tags = sys.argv[3:] or sorted(f[:-7] for f in os.listdir(os.path.join(base, "desc")) if f.endswith(".tsv.gz"))
    os.makedirs(os.path.join(base, "desc_pt"), exist_ok=True)
    for tag in tags:
        ent = os.path.join(base, "desc", tag + ".tsv.gz"); sai = os.path.join(base, "desc_pt", tag + ".tsv.gz")
        if not os.path.exists(ent):
            continue
        feitos = {}
        if os.path.exists(sai):
            with gzip.open(sai, "rt", encoding="utf-8", errors="replace") as f:
                for l in f:
                    k, _, v = l.rstrip("\n").partition("\t")
                    if v: feitos[k] = v
        linhas = []
        with gzip.open(ent, "rt", encoding="utf-8", errors="replace") as f:
            for l in f:
                k, _, v = l.rstrip("\n").partition("\t")
                if k and v and k not in feitos: linhas.append((k, v))
        linhas = linhas[:int(os.environ.get("MAXN", "1000000000"))]   # em partes: o resto fica para a proxima vez
        ini = time.time(); todas = []; mapa = []
        for k, v in linhas:
            fs = frases(v)[:12]   # resumo muito longo: as 12 primeiras frases bastam para a tela
            mapa.append((k, len(fs))); todas += fs
        trad = traduzir_lote(tradutor, sp, todas) if todas else []
        p = 0
        for k, n in mapa:
            feitos[k] = " ".join(trad[p:p + n]).replace("\t", " "); p += n
        with gzip.open(sai + ".tmp", "wt", encoding="utf-8") as f:
            for k, v in feitos.items():
                f.write(k + "\t" + v + "\n")
        os.replace(sai + ".tmp", sai)
        print(f"{tag}: {len(linhas)} resumos novos ({len(todas)} frases) em {time.time() - ini:.0f}s; total {len(feitos)}", flush=True)


if __name__ == "__main__":
    main()
