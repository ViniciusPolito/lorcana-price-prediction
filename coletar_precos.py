"""Baixa um snapshot mensal de preços do Lorcana (TCGplayer via tcgcsv.com) e salva em dados/.

Saídas:
  dados/produtos.csv  -> catálogo atual (produto, coleção, raridade, tipo)
  dados/precos.csv    -> preço de cada produto no dia 1 de cada mês
Rodar de novo só baixa os meses que faltam.
"""
import csv, io, json, os, tempfile, time, urllib.request
from datetime import date
import py7zr

CAT = 71  # Lorcana no TCGplayer
BASE = "https://tcgcsv.com"
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados")
UA = {"User-Agent": "lorcana-price-study"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()


def extra(p, campo):
    return next((e["value"] for e in p.get("extendedData", []) if e["name"] == campo), "")


def produtos():
    grupos = json.loads(get(f"{BASE}/tcgplayer/{CAT}/groups"))["results"]
    linhas = []
    for g in grupos:
        for p in json.loads(get(f"{BASE}/tcgplayer/{CAT}/{g['groupId']}/products"))["results"]:
            raridade = extra(p, "Rarity")
            linhas.append({
                "productId": p["productId"], "groupId": g["groupId"], "colecao": g["name"],
                "lancamento": g["publishedOn"][:10], "nome": p["name"], "numero": extra(p, "Number"),
                "raridade": raridade, "tipo": "carta" if raridade else "selado",
            })
    return linhas


def meses(inicio=date(2024, 3, 1)):  # arquivo do tcgcsv começa em 2024-02-08
    d, hoje = inicio, date.today()
    while d <= hoje:
        yield d
        d = date(d.year + (d.month == 12), d.month % 12 + 1, 1)


def precos_do_dia(d):
    raw = get(f"{BASE}/archive/tcgplayer/prices-{d.isoformat()}.ppmd.7z")
    with tempfile.TemporaryDirectory() as tmp, py7zr.SevenZipFile(io.BytesIO(raw)) as z:
        alvos = [n for n in z.getnames() if f"/{CAT}/" in n and n.endswith("/prices")]
        z.extract(tmp, targets=alvos)
        arquivos = {n: open(os.path.join(tmp, n), encoding="utf-8").read() for n in alvos}
    for nome, txt in arquivos.items():
        for r in json.loads(txt)["results"]:
            yield {"data": d.isoformat(), "groupId": nome.split("/")[2], "productId": r["productId"],
                   "variante": r["subTypeName"], "market": r["marketPrice"], "low": r["lowPrice"], "mid": r["midPrice"]}


def main():
    os.makedirs(DIR, exist_ok=True)
    cat = produtos()
    with open(os.path.join(DIR, "produtos.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cat[0].keys()); w.writeheader(); w.writerows(cat)
    print(f"{len(cat)} produtos")

    caminho = os.path.join(DIR, "precos.csv")
    feitos = set()
    if os.path.exists(caminho):
        with open(caminho, encoding="utf-8") as f:
            feitos = {r["data"] for r in csv.DictReader(f)}
    novo = not os.path.exists(caminho)
    with open(caminho, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["data", "groupId", "productId", "variante", "market", "low", "mid"])
        if novo:
            w.writeheader()
        for d in meses():
            if d.isoformat() in feitos:
                continue
            try:
                linhas = list(precos_do_dia(d))
            except Exception as e:  # dia sem arquivo (ex.: mês atual ainda não fechado)
                print(d, "falhou:", e); continue
            w.writerows(linhas); f.flush()
            time.sleep(5)  # tcgcsv devolve 429 se baixar rápido demais
            print(d, len(linhas), "preços")


if __name__ == "__main__":
    main()
