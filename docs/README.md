# Technical documentation

This document describes how the data is collected, transformed and displayed, which method decisions were made and where the analysis reaches its limits. The project overview, written for readers who do not need the technical detail, lives in the [main README](../README.md).

## Architecture

The project is a batch pipeline written in Python that feeds static HTML pages. There is no database and no server, because the volume fits in CSV files and the pages read the data as JavaScript files generated in the last step. As a result everything works by opening the file straight in the browser, even through the `file://` protocol.

```
tcgcsv.com ──► coletar_precos.py ──► dados/produtos.csv
                                     dados/precos.csv
                                          │
                        exportar_historico.py ──► dados/historico/*.csv
                                          │
                 ┌────────────────────────┴───────────────┐
          gerar_analise.py                         gerar_cartas.py
     dados/analise.js, eventos.csv                 dados/cartas.js
                 │                                        │
     mapa-dados.html, analise.html                  cartas.html
```

File names, column names and page text are in Portuguese, the language the study was written in.

## Data source

Prices come from [tcgcsv.com](https://tcgcsv.com), a public mirror of TCGplayer prices, where Lorcana is category 71. The catalog comes from two endpoints, `/tcgplayer/71/groups` for the sets and `/tcgplayer/71/{groupId}/products` for the products in each one. Historical prices come from the daily archive `/archive/tcgplayer/prices-YYYY-MM-DD.ppmd.7z`, available since February 8, 2024.

Each record carries three prices. The `market` price is computed by TCGplayer from recent sales, `low` is the lowest listing and `mid` is the midpoint of the listings. Every analysis uses `market`, and the other two are kept for future spread studies.

## Pipeline

### 1. Collection (`coletar_precos.py`)

The script downloads the full catalog and one price snapshot per month, always on the 1st, starting in March 2024. Each daily archive is compressed with 7z and PPMd and covers every TCGplayer category, so the script extracts only the category 71 files into a temporary folder with `py7zr`.

Collection is incremental. Before downloading, the script reads the dates already present in `precos.csv`, fetches only the missing months and writes each month as soon as it finishes. There is a 5 second pause between downloads, because the server answers with HTTP 429 when requests come too fast. A month that fails, such as the current month before its archive exists, is logged and skipped without stopping the rest.

### 2. History by level (`exportar_historico.py`)

This step joins prices with the catalog using pandas and splits the result into four product levels. Each set number is the release order of the sets that have a product ending in " Booster Box", which automatically leaves out special and PvE sets.

| File | Content | Filter |
|---|---|---|
| `historico_boxes.csv` | one booster box per set | name ends with " Booster Box" |
| `historico_boosters.csv` | one booster pack per set | " Booster Pack", excluding Sleeved and Collector |
| `historico_cartas.csv` | single cards, every printing | product has a rarity |
| `historico_pve.csv` | Illumineer's Quest line | set name starts with "Illumineer's Quest" |

The `pre_venda` column flags records dated before the official release of the set, when stores are still taking preorders. The script ends with assertions that guarantee a single box and a single pack per set and no sealed product in the card file.

### 3. Page data (`gerar_analise.py` and `gerar_cartas.py`)

`gerar_analise.py` produces `analise.js` with the box series per set (in dollars, divided by MSRP and divided by launch price), the medians per rotation group, the count of special rarities per set, the attendance of official championships and the event timeline. The same timeline goes to `eventos.csv`, meant to be joined with prices in correlation studies.

`gerar_cartas.py` builds a monthly series per card and printing, with 6,303 series from 3,437 cards, and writes them to `cartas.js` as compact arrays to keep the file around 1.5 MB.

### Raw data schema

| File | Rows | Columns |
|---|---|---|
| `produtos.csv` | 4,008 | productId, groupId, colecao, lancamento, nome, numero, raridade, tipo |
| `precos.csv` | 135,638 | data, groupId, productId, variante, market, low, mid |
| `historico_cartas.csv` | 123,857 | data, set, colecao, productId, nome, numero, raridade, variante, market, low, mid, pre_venda |

## Method decisions

**Baseline.** The suggested retail price is the same for every set (24 packs at US$5.99, or US$143.76), but the market rarely trades at that value. Gains are therefore measured against the launch price, defined as the market price in the first month after preorders. For sets 1 to 3, released before the history starts, the baseline is March 2024.

**Preorders.** Preorder months appear in the charts as a dotted line, but they stay out of the medians and of the gain calculation, because they reflect preorders rather than a settled market.

**Median instead of mean.** Card prices have a long tail, since a few rare cards are worth hundreds of times more than commons. The median keeps those few cards from dragging the whole group.

**Per card gain.** In the aggregate card chart, each series is divided by its own launch price before the median is taken. That way the arrival of a new set, with pricier or cheaper cards, does not distort the trend.

**Rotation groups.** Sets are grouped by when they leave the Core format. Sets 1 to 4 left in September 2025, sets 5 to 8 in July 2026, and sets 9 to 14 make up the current Core.

## Front end

The pages use plain HTML, CSS and JavaScript, with no libraries and no external calls. Charts are hand drawn SVG, resized with `ResizeObserver`, and they all share the same interaction model. Hovering shows the monthly value with a guide line, clicking and dragging between two months computes the percentage change, and the Esc key clears the selection. Each chart keeps its own state, so interacting with one does not affect the others.

Price scales are logarithmic, because a card going from US$1 to US$2 and another going from US$100 to US$200 gained the same and should show the same slope. Color palettes were validated for color vision deficiency, and the light and dark themes follow the system preference through `light-dark()`.

## How to reproduce

```bash
pip install pandas py7zr
python coletar_precos.py      # catalog and monthly prices, resumes where it stopped
python exportar_historico.py  # history by level, with assertions
python gerar_analise.py       # analise.js and eventos.csv
python gerar_cartas.py        # cartas.js
```

Order matters, because each step reads the output of the previous one. Then open `index.html` in a browser.

## Limitations

The history has monthly resolution, so moves that last a few days, such as spikes right after an announcement, are invisible. The data are also market prices rather than individual sales, which rules out measuring volume and liquidity. In addition, the scope covers only the American TCGplayer market, without Cardmarket (Europe) or Asian markets.

The 34 month window includes only two Core rotations, which is too few to separate the rotation effect from other factors such as reprints, rarity changes and audience growth. Finally, the computed margins do not subtract platform fees, shipping or taxes, and those costs can eat a large share of the gain on low value products.
