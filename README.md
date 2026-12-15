# Lorcana, preço e revenda

**Vale a pena comprar produtos de um jogo de cartas colecionáveis para revender com margem?** Este projeto responde essa pergunta com dados. Analisei quase três anos de preços de mercado de Disney Lorcana, o jogo de cartas da Disney, para descobrir quais produtos valorizam, quais perdem valor e qual evento do jogo antecipa essas mudanças.

## O problema de negócio

O mercado secundário de jogos de cartas é grande e ativo, e muita gente compra caixas lacradas apostando que elas vão valer mais no futuro. Essa aposta, porém, costuma ser feita por intuição. Algumas coleções realmente sobem, enquanto outras passam anos abaixo do preço pago, e quem compra errado fica com estoque parado.

A pergunta que guiou o projeto foi, portanto, bem objetiva. Existe um padrão que permita escolher, antes da compra, os produtos com mais chance de render margem na revenda?

## Como fiz

Construí um pipeline de dados completo, da coleta até a visualização. Primeiro reuni 135 mil registros de preço de mais de 4 mil produtos a partir do histórico público do TCGplayer, o maior marketplace de cartas dos Estados Unidos. Em seguida organizei esses dados em quatro níveis (booster box, pacote avulso, carta avulsa e produtos PvE) e cruzei os preços com os eventos do jogo, como lançamentos, reimpressões, mudanças de raridade e rotações de formato.

Uma decisão de método fez diferença no resultado. Em vez de comparar o preço de hoje com o preço sugerido de fábrica, que quase nunca é praticado, comparei com o preço real de mercado no mês de lançamento. Essa troca mostra o retorno de quem de fato comprou na época, e não o de um cenário teórico.

Por fim, transformei a análise em páginas interativas. Nelas é possível filtrar coleções e raridades, passar o mouse para ver o preço de cada mês e arrastar entre duas datas para calcular o ganho ou a perda.

## O que descobri

**Booster boxes lacrados valorizam, e a rotação do formato competitivo é o gatilho mais visível.** Quando as coleções mais antigas deixaram de valer para torneios, em julho de 2026, os boxes de todos os grupos subiram de uma vez e não voltaram ao patamar anterior.

**Coleções que continuam no formato competitivo sobem mais.** Em dezembro de 2026, o box típico das coleções ainda válidas para torneio valia 1,78 vez o preço de lançamento, contra cerca de 1,25 vez nas coleções que já saíram do formato. Como essas coleções ainda terão anos de uso no jogo, elas atraem jogadores e colecionadores ao mesmo tempo.

**Cartas avulsas, ao contrário, perdem valor com o tempo.** A carta típica valia 0,75 vez o preço de lançamento no fim do período, e 68% estavam abaixo do valor inicial. As raridades altas sofrem mais, como as Lendárias, que fecharam em 0,39 vez.

**A recomendação prática é clara.** O box lacrado é o produto mais promissor para revenda, enquanto a carta avulsa funciona melhor como compra de oportunidade, depois que o preço já caiu.

## Os limites, ditos com honestidade

O conjunto de dados ainda é pequeno. São 34 meses de histórico e só duas rotações de formato, e a primeira delas não mostrou a mesma alta da segunda. Por isso trato a relação entre rotação e valorização como uma tendência forte, que precisa de mais ciclos para virar regra. Além disso, os preços são do mercado americano e ainda não descontam taxas de plataforma e frete.

## O que este projeto mostra sobre como trabalho

**Começo pela pergunta de negócio.** O projeto não nasceu de uma base de dados interessante, mas de uma decisão de compra que precisava de evidência.

**Construo o caminho inteiro.** A coleta é automática e incremental, respeita os limites do servidor de origem e retoma de onde parou. O tratamento tem verificações que falham se os dados vierem errados.

**Questiono a métrica antes de confiar nela.** A troca do preço sugerido pelo preço real de lançamento mudou a leitura dos resultados, e foi uma escolha deliberada.

**Comunico para quem decide.** Os achados viram gráficos interativos que qualquer pessoa consegue explorar, e as conclusões vêm acompanhadas dos seus limites.

**Cuido dos dados.** Tudo roda localmente, sem servidores de terceiros e sem expor a pesquisa.

## Tecnologias

Python e pandas para coleta e tratamento, HTML, CSS e JavaScript puros com gráficos SVG feitos à mão para a visualização, e paletas de cores validadas para pessoas com daltonismo. O projeto não depende de nenhuma biblioteca de front-end.

## Para ir mais fundo

A [documentação técnica](docs/README.md) descreve a arquitetura, o esquema dos dados, cada decisão de método e como reproduzir a análise do zero. Para ver as páginas, basta clonar o repositório e abrir o `index.html` no navegador.
