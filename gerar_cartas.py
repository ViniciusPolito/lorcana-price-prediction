"""Prepara dados/cartas.js para a página cartas.html (uma série mensal de preço por carta e versão).

Rodar depois de exportar_historico.py e gerar_analise.py (usa a base de lançamento de cada set).
"""
import json, os
import pandas as pd

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados")
c = pd.read_csv(os.path.join(DIR, "historico", "historico_cartas.csv"))
b = pd.read_csv(os.path.join(DIR, "historico", "historico_boxes.csv"))
meses = sorted(set(c.data) | set(b.data))

# mês de lançamento de cada set = primeiro mês fora da pré-venda no box
base = {int(s): meses.index(g[~g.pre_venda].data.min()) for s, g in b.groupby("set") if (~g.pre_venda).any()}

p = c.pivot_table(index=["productId", "variante"], columns="data", values="market").reindex(columns=meses)
info = c.drop_duplicates(["productId", "variante"]).set_index(["productId", "variante"])
foil = {"Normal": "N", "Cold Foil": "F", "Holofoil": "F", "Foil": "F"}

cards = []
for (pid, var), row in p.iterrows():
    r = info.loc[(pid, var)]
    cards.append([int(pid), r.nome, int(r.set), r.raridade, var, foil.get(var, "F"), str(r.numero),
                  [None if pd.isna(v) else round(float(v), 2) for v in row]])

DATA = {"meses": [m[:7] for m in meses], "base": base,
        "sets": {int(s): n for s, n in c.drop_duplicates("set").set_index("set").colecao.items()},
        "cards": cards}
with open(os.path.join(DIR, "cartas.js"), "w", encoding="utf-8") as f:
    f.write("const DATA = " + json.dumps(DATA, ensure_ascii=False, separators=(",", ":")) + ";\n")

assert len(cards) == len(p) and all(len(x[7]) == len(meses) for x in cards)
print(f"{len(cards)} séries, {c.productId.nunique()} cartas, {os.path.getsize(os.path.join(DIR, 'cartas.js')) / 1e6:.1f} MB")
