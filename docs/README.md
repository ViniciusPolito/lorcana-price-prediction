# Documentação técnica

Este documento descreve como os dados são coletados, transformados e exibidos, quais decisões de método foram tomadas e onde estão os limites da análise. A visão geral do projeto, pensada para quem não precisa do detalhe técnico, está no [README principal](../README.md).

## Arquitetura

O projeto é um pipeline em lote, escrito em Python, que alimenta páginas HTML estáticas. Não há banco de dados nem servidor, porque o volume cabe em arquivos CSV e as páginas leem os dados como scripts JavaScript gerados na etapa final. Por isso tudo funciona abrindo o arquivo direto no navegador, inclusive pelo protocolo `file://`.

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

## Fonte de dados

Os preços vêm do [tcgcsv.com](https://tcgcsv.com), um espelho público dos preços do TCGplayer. Lorcana é a categoria 71. O catálogo sai de dois endpoints, `/tcgplayer/71/groups` para as coleções e `/tcgplayer/71/{groupId}/products` para os produtos de cada uma. Os preços históricos saem do arquivo diário `/archive/tcgplayer/prices-AAAA-MM-DD.ppmd.7z`, disponível desde 8 de fevereiro de 2024.

Cada registro traz três preços. O `market` é o preço de mercado calculado pelo TCGplayer a partir das vendas recentes, o `low` é a menor oferta listada e o `mid` é o ponto médio das ofertas. Todas as análises usam o `market`, e os outros dois ficam guardados para estudos futuros de spread.

## Pipeline

### 1. Coleta (`coletar_precos.py`)

O script baixa o catálogo completo e um retrato de preços por mês, sempre no dia 1, a partir de março de 2024. Cada arquivo diário vem comprimido em 7z com PPMd e cobre todas as categorias do TCGplayer, então o script extrai apenas os arquivos da categoria 71 para uma pasta temporária com `py7zr`.

A coleta é incremental. Antes de baixar, o script lê as datas que já existem em `precos.csv` e só busca os meses que faltam, gravando cada mês assim que termina. Entre downloads há uma pausa de 5 segundos, porque o servidor responde com HTTP 429 quando as requisições vêm rápido demais. Um mês que falha, como o mês corrente ainda sem arquivo, é registrado no log e pulado sem interromper o resto.

### 2. Histórico por nível (`exportar_historico.py`)

Esta etapa cruza preços e catálogo com pandas e separa o resultado em quatro níveis de produto. O número de cada set é a ordem de lançamento das coleções que têm um produto terminado em " Booster Box", o que exclui automaticamente coleções especiais e PvE.

| Arquivo | Conteúdo | Filtro |
|---|---|---|
| `historico_boxes.csv` | um booster box por set | nome termina em " Booster Box" |
| `historico_boosters.csv` | um pacote avulso por set | " Booster Pack", sem Sleeved nem Collector |
| `historico_cartas.csv` | cartas avulsas, todas as variantes | produto com raridade |
| `historico_pve.csv` | linha Illumineer's Quest | coleção começa com "Illumineer's Quest" |

A coluna `pre_venda` marca os registros com data anterior ao lançamento oficial da coleção, quando as lojas ainda vendem encomendas. O script termina com asserções que garantem um único box e um único pacote por coleção e nenhum produto selado no arquivo de cartas.

### 3. Dados das páginas (`gerar_analise.py` e `gerar_cartas.py`)

O `gerar_analise.py` produz `analise.js` com as séries de box por set (em dólar, dividido pelo preço sugerido e dividido pelo preço de lançamento), as medianas por grupo de rotação, a contagem de raridades especiais por set, o público dos campeonatos oficiais e a linha do tempo de eventos. A mesma linha do tempo vai para `eventos.csv`, pensada para cruzar com os preços em análises de correlação.

O `gerar_cartas.py` monta uma série mensal por carta e variante, com 6.303 séries de 3.437 cartas, e grava tudo em `cartas.js` num formato compacto de listas para manter o arquivo em cerca de 1,5 MB.

### Esquema dos dados brutos

| Arquivo | Linhas | Colunas |
|---|---|---|
| `produtos.csv` | 4.008 | productId, groupId, colecao, lancamento, nome, numero, raridade, tipo |
| `precos.csv` | 135.638 | data, groupId, productId, variante, market, low, mid |
| `historico_cartas.csv` | 123.857 | data, set, colecao, productId, nome, numero, raridade, variante, market, low, mid, pre_venda |

## Decisões de método

**Base de comparação.** O preço sugerido de varejo é igual para todas as coleções (24 pacotes a US$ 5,99, ou US$ 143,76), mas o mercado raramente pratica esse valor. Por isso a valorização é medida contra o preço de lançamento, definido como o preço de mercado no primeiro mês após a pré-venda. Para os sets 1 a 3, lançados antes do início do histórico, a base é março de 2024.

**Pré-venda.** Os meses de pré-venda entram nos gráficos em linha pontilhada, mas ficam fora das medianas e do cálculo de valorização, porque refletem encomendas e não o mercado estabelecido.

**Mediana em vez de média.** Os preços de cartas têm cauda longa, já que poucas cartas raras valem centenas de vezes mais que as comuns. A mediana evita que essas poucas cartas puxem o resultado do grupo inteiro.

**Valorização por carta.** No gráfico agregado de cartas, cada série é dividida pelo próprio preço de lançamento antes de calcular a mediana. Assim a entrada de um set novo, com cartas mais caras ou mais baratas, não distorce a tendência.

**Grupos de rotação.** Os sets são agrupados pelo momento em que saem do formato Core. Os sets 1 a 4 saíram em setembro de 2025, os sets 5 a 8 em julho de 2026, e os sets 9 a 14 formam o Core atual.

## Front-end

As páginas usam HTML, CSS e JavaScript puros, sem bibliotecas e sem chamadas externas. Os gráficos são SVG desenhados à mão, redimensionados com `ResizeObserver`, e todos seguem o mesmo padrão de interação. Passar o mouse mostra o valor do mês com uma linha guia, clicar e arrastar entre dois meses calcula a variação percentual, e a tecla Esc limpa a seleção. Cada gráfico guarda o próprio estado, então interagir com um não afeta os outros.

As escalas de preço são logarítmicas, porque uma carta que vai de US$ 1 para US$ 2 e outra que vai de US$ 100 para US$ 200 tiveram a mesma valorização e devem aparecer com a mesma inclinação. As paletas de cores foram validadas para daltonismo, e o tema claro e escuro segue a preferência do sistema por `light-dark()`.

## Como reproduzir

```bash
pip install pandas py7zr
python coletar_precos.py      # catálogo e preços mensais, retoma de onde parou
python exportar_historico.py  # históricos por nível, com asserções
python gerar_analise.py       # analise.js e eventos.csv
python gerar_cartas.py        # cartas.js
```

A ordem importa, porque cada etapa lê o resultado da anterior. Depois basta abrir `index.html` no navegador.

## Limitações

O histórico tem resolução mensal, então movimentos de poucos dias, como picos logo após um anúncio, ficam invisíveis. Os dados também são preços de mercado e não vendas individuais, o que impede medir volume e liquidez. Além disso, o recorte cobre apenas o mercado americano do TCGplayer, sem Cardmarket (Europa) nem mercados asiáticos.

O período de 34 meses inclui só duas rotações do Core, o que é pouco para separar o efeito da rotação de outros fatores, como reimpressões, mudanças de raridade e o crescimento do público. Por fim, as margens calculadas não descontam taxas da plataforma, frete nem impostos, e esses custos podem consumir boa parte do ganho em produtos de valor baixo.
