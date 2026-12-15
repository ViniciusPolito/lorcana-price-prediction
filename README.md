<div align="center">

<img src="docs/img/duelo.gif" alt="Dois personagens em pixel art jogando cartas numa mesa, à noite" width="576">

# Lorcana, preço e revenda

**Quais produtos de um jogo de cartas valorizam, e quando vale comprar para revender?**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![SVG](https://img.shields.io/badge/gráficos-SVG-FFB13B)

</div>

## O cenário

Disney Lorcana é um jogo de cartas colecionáveis lançado em 2023, e boa parte dos jogadores compra caixas lacradas acreditando que elas vão valer mais no futuro. Algumas coleções de fato sobem, mas outras passam anos abaixo do preço pago, e quem escolhe pela intuição acaba com estoque parado.

## O desafio

Eu queria trocar essa intuição por evidência. A meta era descobrir, com dados reais de mercado, se comprar booster boxes ou cartas avulsas para revender rende margem e qual sinal indica a hora certa de comprar.

## O caminho

Montei um pipeline em Python que coleta o histórico de preços do TCGplayer, o maior marketplace de cartas dos Estados Unidos, e organiza 135 mil registros de mais de 4 mil produtos por mês, de março de 2024 a dezembro de 2026. Depois cruzei esses preços com os eventos do jogo, como lançamentos, reimpressões e rotações do formato competitivo.

Uma escolha de método mudou a leitura. Em vez de comparar com o preço sugerido de fábrica, que o mercado quase nunca pratica, comparei cada produto com o próprio preço no mês de lançamento, o que mostra o retorno real de quem comprou na época.

Por fim, transformei tudo em páginas interativas, nas quais é possível filtrar por coleção e raridade e arrastar o mouse entre duas datas para calcular o ganho ou a perda.

<p align="center"><img src="docs/img/cartas.png" alt="Gráfico de cartas com seleção arrastada mostrando alta de 51% entre set/25 e nov/26" width="800"><br><sub>Arrastar entre dois meses calcula a variação. Aqui, as cartas Enchanted e Iconic subiram 51% entre set/25 e nov/26.</sub></p>

## O que os números mostraram

**A rotação do formato competitivo foi o gatilho mais visível.** Quando as coleções antigas deixaram de valer para torneios, em julho de 2026, os boxes de todos os grupos subiram de uma vez e se mantiveram acima do preço de lançamento.

<p align="center"><img src="docs/img/rotacao.png" alt="Mediana dos boxes dividida pelo preço de lançamento, por grupo de rotação" width="800"></p>

**Quem segue no formato valoriza mais.** Em dezembro de 2026, o box típico das coleções ainda válidas para torneio valia 1,78 vez o preço de lançamento, contra cerca de 1,25 vez nas que já saíram, porque continuam atraindo jogadores e colecionadores ao mesmo tempo.

**Carta avulsa tende a perder valor.** A carta típica fechou o período em 0,75 vez o preço de lançamento, e 68% delas ficaram abaixo do valor inicial.

<p align="center"><img src="docs/img/sets.png" alt="Pequenos gráficos do preço do box de cada coleção" width="800"></p>

A conclusão prática é que o box lacrado é o produto mais promissor para revenda, enquanto a carta avulsa funciona melhor como compra de oportunidade, depois da queda. Ainda assim, o histórico tem só 34 meses e duas rotações, e a primeira delas não repetiu a alta da segunda, então trato esse padrão como uma tendência forte que precisa de mais ciclos para virar regra.

<details>
<summary><b>Ver o mapa de calor de todos os boxes</b></summary>
<br>
<img src="docs/img/boxes.png" alt="Mapa de calor do preço de cada booster box ao longo dos meses" width="800">
</details>

## Para explorar

Basta clonar o repositório e abrir o `index.html` no navegador, já que as páginas rodam localmente, sem servidor e sem dependências. A [documentação técnica](docs/README.md) detalha a arquitetura, o esquema dos dados, as decisões de método e como atualizar tudo do zero.
