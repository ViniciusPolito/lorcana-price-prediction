"""Prepara os dados da página analise.html e a tabela de eventos para correlação.

Saídas:
  dados/analise.js   -> const DATA = {...}, lido pela página (funciona abrindo o arquivo direto)
  dados/eventos.csv  -> linha do tempo de eventos (lançamentos, reimpressões, rotações, mudanças de raridade)
Rodar depois de exportar_historico.py.
"""
import json, os
import pandas as pd

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados")
MSRP = 143.76  # 24 x $5,99, igual em todas as coleções
H = os.path.join(DIR, "historico")

b = pd.read_csv(os.path.join(H, "historico_boxes.csv"))
c = pd.read_csv(os.path.join(H, "historico_cartas.csv"))

sets = b.drop_duplicates("set").set_index("set").colecao.to_dict()
lanc = pd.read_csv(os.path.join(DIR, "produtos.csv")).drop_duplicates("colecao").set_index("colecao").lancamento
meses = sorted(b.data.unique())

# box ÷ MSRP por set e mês
usd = b.pivot_table(index="data", columns="set", values="market").reindex(meses)
x = (usd / MSRP).round(3)

# base de lançamento: primeiro mês fora da pré-venda (o que se pagava no mercado logo após lançar)
pos = b[~b.pre_venda].sort_values("data").groupby("set").first()
lbase = {int(s): {"mes": r.data[:7], "preco": round(float(r.market), 2), "i": meses.index(r.data)} for s, r in pos.iterrows()}
xl = pd.DataFrame({s: usd[s] / lbase[s]["preco"] for s in lbase}).round(3)

# grupos de rotação: mediana do box ÷ preço de lançamento, só meses depois do lançamento
grupos = {"Sets 1 a 4": [1, 2, 3, 4], "Sets 5 a 8": [5, 6, 7, 8], "Sets 9 a 14": [9, 10, 11, 12, 13, 14]}
med = {}
for g, ss in grupos.items():
    vals = []
    for i, m in enumerate(meses):
        ok = [s for s in ss if s in lbase and i >= lbase[s]["i"] and pd.notna(xl.at[m, s])]
        vals.append(round(float(xl.loc[m, ok].median()), 3) if ok else None)
    med[g] = vals

# raridades especiais por set
u = c.drop_duplicates("productId")
rar = u[u.raridade.isin(["Enchanted", "Epic", "Iconic"])].pivot_table(
    index="set", columns="raridade", values="productId", aggfunc="count").fillna(0).astype(int)
base = u[u.raridade.isin(["Common", "Uncommon", "Rare", "Super Rare", "Legendary"])].groupby("set").size()

eventos = [
    ("2023-11", "reimpressao", "Reimpressão de The First Chapter e Rise of the Floodborn chega às lojas (EUA)", "1,2"),
    ("2024-01", "reimpressao", "Reimpressão chega à Europa", "1,2"),
    ("2024-02", "raridade", "Into the Inklands: Enchanted passam de 12 para 18 por set", "3"),
    ("2025-08", "raridade", "Fabled: entram 18 Epic e 2 Iconic por set", "9"),
    ("2025-09", "rotacao", "Rotação 1: sets 1 a 4 saem do Core", "1,2,3,4"),
    ("2026-07", "rotacao", "Rotação 2: sets 5 a 8 saem do Core", "5,6,7,8"),
    ("2027-02", "produto", "Into the Inkdark: primeiro Collector Booster", "15"),
] + [(lanc[n][:7], "lancamento", f"Lançamento do set {s}: {n}", str(s)) for s, n in sets.items()]
ev = pd.DataFrame(eventos, columns=["mes", "tipo", "descricao", "sets"]).sort_values("mes")
ev.to_csv(os.path.join(DIR, "eventos.csv"), index=False, encoding="utf-8")

# público de DLCs (Disney Lorcana Challenge) encontrado em fontes públicas
dlc = [["2024-05", "Lille", 2048], ["2024-05", "Atlanta", 1992], ["2025-10", "Milwaukee", 2028],
       ["2026-01", "Richmond", 2052], ["2026-03", "Ghent", 4054], ["2026-06", "Indianapolis", 1747],
       ["2026-10", "Bangkok", 778], ["2026-11", "London", 1633]]

DATA = {
    "meses": [m[:7] for m in meses],
    "sets": {int(s): n for s, n in sets.items()},
    "lanc": {int(s): lanc[n][:7] for s, n in sets.items()},
    "box": {int(s): [None if pd.isna(v) else float(v) for v in x[s]] for s in x.columns},
    "boxL": {s: [None if pd.isna(v) else float(v) for v in xl[s]] for s in xl.columns},
    "base": lbase,
    "boxUsd": {int(s): [None if pd.isna(v) else round(float(v), 2) for v in usd[s]] for s in usd.columns},
    "grupos": med,
    "raridade": [{"set": int(s), "base": int(base[s]), **{k: int(rar.at[s, k]) if k in rar else 0 for k in ["Enchanted", "Epic", "Iconic"]}} for s in rar.index],
    "dlc": dlc,
    "eventos": ev.to_dict("records"),
}
with open(os.path.join(DIR, "analise.js"), "w", encoding="utf-8") as f:
    f.write("const DATA = " + json.dumps(DATA, ensure_ascii=False) + ";\n")

# checagens
assert len(DATA["raridade"]) == 14 and all(r["base"] > 190 for r in DATA["raridade"])
assert all(len(v) == len(meses) for v in med.values())
print("ok:", len(meses), "meses,", len(ev), "eventos; medianas jun->jul/26:",
      {g: (v[meses.index("2026-06-01")], v[meses.index("2026-07-01")]) for g, v in med.items()})
