"""Separa dados/precos.csv em um histórico por nível: boxes, boosters, cartas e PvE (Illumineer's Quest).

Rodar depois de coletar_precos.py. Saída em dados/historico/.
"""
import os
import pandas as pd

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados")
OUT = os.path.join(DIR, "historico")

p = pd.read_csv(os.path.join(DIR, "produtos.csv"))
x = pd.read_csv(os.path.join(DIR, "precos.csv"))

# coleções principais = as que têm Booster Box; número do set pela ordem de lançamento
principais = p[p.nome.str.endswith(" Booster Box")].sort_values("lancamento")
set_num = {g: i + 1 for i, g in enumerate(principais.groupId)}
pve = p[p.colecao.str.startswith("Illumineer's Quest")].groupId.unique()

d = x.merge(p, on=["productId", "groupId"])
d["set"] = d.groupId.map(set_num).astype("Int64")
d["nome"] = d.nome.str.replace("Disney Lorcana: ", "", regex=False)
# pré-venda: snapshot tirado antes do lançamento da coleção (lojas vendendo encomendas)
d["pre_venda"] = d.data < d.lancamento
cols = ["data", "set", "colecao", "productId", "nome", "numero", "raridade", "variante", "market", "low", "mid", "pre_venda"]

niveis = {
    "boxes": d[d.groupId.isin(set_num) & d.nome.str.endswith(" Booster Box")],
    "boosters": d[d.groupId.isin(set_num) & d.nome.str.endswith(" Booster Pack") & ~d.nome.str.contains("Sleeved|Collector")],
    "cartas": d[d.groupId.isin(set_num) & (d.tipo == "carta")],
    "pve": d[d.groupId.isin(pve)],
}

os.makedirs(OUT, exist_ok=True)
for nome, df in niveis.items():
    df = df.sort_values(["set", "colecao", "productId", "variante", "data"])[cols]
    df.to_csv(os.path.join(OUT, f"historico_{nome}.csv"), index=False, encoding="utf-8")
    print(f"{nome:9} {len(df):>7} linhas  {df.productId.nunique():>5} produtos  {df.data.min()} a {df.data.max()}")

# checagem: um box e um booster por coleção, e nada de selado no arquivo de cartas
assert niveis["boxes"].groupby("groupId").productId.nunique().eq(1).all()
assert niveis["boosters"].groupby("groupId").productId.nunique().eq(1).all()
assert (niveis["cartas"].tipo == "carta").all()
