# Lorcana, preço e revenda

Este projeto nasceu de uma pergunta prática. Vale a pena comprar booster boxes e cartas de Disney Lorcana para revender depois com margem? Para responder, reuni o histórico de preços de mercado do TCGplayer e montei um conjunto de páginas que mostram como cada coleção, cada box e cada carta se comportaram desde o lançamento.

O objetivo final é um modelo preditivo que indique, antes da compra, quais produtos têm mais chance de valorizar. Este repositório guarda o primeiro passo desse caminho, que é a coleta dos dados, a organização do histórico e a análise visual.

## De onde vêm os dados

Os preços vêm do [tcgcsv.com](https://tcgcsv.com), que espelha diariamente os preços de mercado do TCGplayer, o maior marketplace de cartas dos Estados Unidos. A coleta pega um retrato por mês, sempre no dia 1, de março de 2024 a dezembro de 2026. São 34 meses, 4.008 produtos e cerca de 135 mil registros de preço, cobrindo booster boxes, pacotes avulsos, cartas avulsas (normal e foil) e as coleções PvE da linha Illumineer's Quest.

Esses números são preços de mercado, e não vendas individuais. Por isso eles mostram a tendência de cada produto, mas não dizem quantas unidades trocaram de mão em cada mês.

Como o preço sugerido de varejo é o mesmo para todas as coleções (24 pacotes a US$ 5,99, ou US$ 143,76 por box), a comparação usa o preço de cada box no primeiro mês após a pré-venda. Assim a valorização mede o que de fato aconteceu com quem comprou no lançamento.

## O que os dados mostram

### A rotação do Core mexe com os boxes

O formato Core do Lorcana gira de tempos em tempos, e as coleções mais antigas deixam de valer para o jogo competitivo. A primeira rotação tirou os sets 1 a 4 em setembro de 2025, e a segunda tirou os sets 5 a 8 em julho de 2026.

A segunda rotação foi o momento mais claro de alta. Entre junho e julho de 2026, a mediana dos boxes de todos os grupos subiu de uma vez, e desde então nenhum deles voltou para perto do preço de lançamento. A primeira rotação, porém, não teve o mesmo efeito, porque os boxes dos sets 1 a 4 chegaram a cair antes de se recuperar. Com só duas rotações no histórico, a tendência existe, mas ainda não dá para tratá-la como regra.

| Grupo de sets | Jun/2026 | Jul/2026 | Dez/2026 |
|---|---|---|---|
| Sets 1 a 4 (saíram do Core em 2025) | 1,03× | 1,15× | 1,25× |
| Sets 5 a 8 (saíram do Core em 2026) | 0,84× | 1,18× | 1,24× |
| Sets 9 a 14 (Core atual) | 1,02× | 1,81× | 1,78× |

*Mediana do preço do box dividido pelo preço de lançamento de cada set.*

### Quem continua no Core valoriza mais

Os sets que seguem valendo para o jogo foram os que mais subiram. Em dezembro de 2026, o box típico dos sets 9 a 14 valia 1,78 vez o preço de lançamento, enquanto os grupos que já rotacionaram ficaram perto de 1,25 vez. Esses sets ainda terão vida longa no formato competitivo, então continuam sendo procurados tanto por quem joga quanto por quem coleciona, e essa demanda dupla sustenta o preço.

### Carta avulsa tende a perder valor

O comportamento das cartas avulsas vai no sentido contrário. Comparando cada carta com o próprio preço de lançamento, a carta típica valia 0,75 vez esse preço em dezembro de 2026, e 68% delas estavam abaixo do valor inicial. A queda é mais forte nas raridades que puxam o preço da abertura do box, já que as Lendárias medianas fecharam em 0,39 vez o lançamento e as Super raras em 0,54 vez.

Os sets mais antigos perdem mais, o que reforça a ideia de que a carta solta acompanha a relevância no jogo. A carta mediana dos sets 1 a 4 vale 0,62 vez o preço de lançamento, contra 0,88 vez nos sets 9 a 14. A exceção são as Iconic, que valorizaram, mas elas são só 12 séries no histórico, então esse resultado ainda pesa pouco.

## Conclusão

O conjunto de dados ainda é pequeno, com menos de três anos de preços e apenas duas rotações do Core. Mesmo assim, o desenho que aparece é consistente. Os booster boxes tendem a valorizar perto da virada de rotação, e os sets que permanecem no Core sobem mais porque terão vida útil maior no jogo. As cartas avulsas, ao contrário, costumam perder valor com o tempo, principalmente as raridades altas e as de sets antigos.

Na prática, isso sugere que o box lacrado é o produto mais promissor para revenda, desde que a margem cubra as taxas da plataforma e o frete. Já a carta avulsa funciona melhor como compra de oportunidade, depois que o preço caiu, do que como aposta de valorização.

## Como usar

As páginas abrem direto no navegador, sem servidor e sem chamadas externas. Basta abrir o `index.html`, que leva às três análises.

A página **Booster boxes** (`mapa-dados.html`) explica de onde vêm os dados, como os produtos se organizam e quanto cada box vale ao longo do tempo. A página **Por set** (`analise.html`) cruza raridade, rotação e reimpressões e traz um gráfico por coleção. A página **Cartas** (`cartas.html`) permite filtrar por set, raridade, versão e nome, e leva direto para a página da carta no TCGplayer.

Em todos os gráficos, passar o mouse mostra o preço do mês, e clicar e arrastar entre dois meses calcula a variação percentual.

## Como atualizar os dados

Os scripts precisam de Python 3 com `pandas` e `py7zr`. Rode-os nesta ordem, porque cada um usa o resultado do anterior.

```bash
pip install pandas py7zr
python coletar_precos.py      # baixa catálogo e preços mensais (retoma de onde parou)
python exportar_historico.py  # gera os históricos de boxes, pacotes, cartas e PvE
python gerar_analise.py       # gera os dados das páginas de boxes e por set
python gerar_cartas.py        # gera os dados da página de cartas
```

A coleta faz uma pausa entre downloads para respeitar o limite do tcgcsv.com.

## Próximos passos

O próximo passo é transformar essas tendências em um modelo. Para isso, a ideia é acompanhar as próximas rotações, separar as cartas que estão no meta competitivo das que valem só pela arte e incluir o custo real de revenda (taxas, frete e preço de compra no atacado). Com mais rotações no histórico, a relação entre rotação e valorização deixa de ser uma suspeita e passa a ser medida.
