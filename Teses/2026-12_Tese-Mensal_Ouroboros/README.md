# O ouroboros da IA e a fuga pela bolsa brasileira

**Tese do mês · Legacy Research · Dezembro de 2026**

> Material de estudo de um laboratório de universitários. Não é recomendação de investimento.

## Resumo

A inteligência artificial virou um ouroboros, a cobra que come o próprio rabo: a Nvidia financia quem compra os chips dela, e esse dinheiro volta como receita da própria Nvidia. As big techs já gastam mais do que geram de caixa para sustentar esse ciclo.

Quem investe em S&P 500, Nasdaq ou BDRs de big tech está, sem perceber, dentro dessa cobra. A bolsa brasileira tem quase nenhuma empresa de tecnologia, então funciona como uma rota de fuga. Mas essa fuga tem pedágio: o risco fiscal e a desaceleração da economia brasileira.

## A tese

Se a bolha da IA continuar esvaziando devagar, sem virar crise, a bolsa brasileira vai render mais do que a Nasdaq nos próximos três meses, medida em dólar.

## Prazo

- **Estudo iniciado:** 27/11/2026
- **Publicação:** 07/12/2026
- **Marco zero:** fechamento de 04/12/2026, último pregão antes da publicação
- **Fim (placar final):** 26/02/2027, último pregão de fevereiro

**Placar ao vivo:** [legacyresearch.github.io/teses.html](https://legacyresearch.github.io/teses.html), atualizado todo dia útil às 19h30.

## Como medimos

- **Bolsa brasileira:** Ibovespa convertido em dólar (pontos do Ibovespa divididos pelo dólar do dia). Usamos em dólar porque é assim que o investidor estrangeiro, quem tenta fugir da cobra, enxerga o retorno.
- **Bolsa americana:** índice Nasdaq Composite.
- **Dólar:** dólar comercial, fechamento do dia.
- Todos os valores são de fechamento.

## Regras do veredito

Escritas antes do resultado e não mudam depois.

| Resultado | Condição no dia 26/02/2027 |
| --- | --- |
| Acertou | O Ibovespa em dólar rendeu mais que a Nasdaq desde o marco zero **e** o dólar está abaixo do valor do marco zero (R$ 5,7084) |
| Acertou em parte | Só uma das duas condições aconteceu |
| Errou | Nenhuma das duas aconteceu |

### A tese é encerrada antes do prazo, como erro, se:

1. O dólar fechar acima de R$ 6,10 em qualquer dia; ou
2. O Ibovespa em dólar e a Nasdaq caírem, os dois, mais de 10% desde o marco zero.

> **Ajuste feito antes da publicação.** A primeira versão das regras pedia dólar abaixo de R$ 5,60 e encerrava a tese com dólar acima de R$ 5,90. Na véspera do post, o dólar já fechava em R$ 5,71, então ajustamos as duas regras ao nível do marco zero em 07/12/2026, antes de publicar. Daqui para frente, elas não mudam.

## Marco zero

Foto do mercado no fechamento de 04/12/2026, o último pregão antes da publicação. Os dados estão em `dados/marco_zero.csv`.

| Indicador | Valor |
| --- | --- |
| Ibovespa | 170.284 pontos |
| Dólar | R$ 5,7084 |
| Ibovespa em dólar | US$ 29.830 (pontos ÷ dólar) |
| Nasdaq Composite | 24.186,78 pontos |
| Fluxo estrangeiro na B3 em novembro | –R$ 7,3 bilhões até 24/11 |

Do marco zero em diante, os fechamentos diários vêm do Yahoo Finance (`^BVSP`, `BRL=X` e `^IXIC`) e ficam no [placar do site](https://github.com/LegacyResearch/LegacyResearch.github.io/blob/main/dados/teses/ouroboros/placar.csv).

## Acompanhamento

| Etapa | Data | Status |
| --- | --- | --- |
| Marco zero | 04/12/2026 (publicada em 07/12) | Publicado |
| Checkpoint 1 | 06/01/2027 | Aguardando |
| Checkpoint 2 | 05/02/2027 | Aguardando |
| Placar final | 26/02/2027 | Aguardando |

Os números de cada checkpoint ficam em `dados/checkpoints.csv`, e o resultado final em `placar.md`.

## O que tem nesta pasta

- `README.md`: este arquivo, com a tese e as regras
- `fontes.md`: todas as fontes, com links
- `dados/`: os números usados, em CSV
- `graficos/`: os gráficos e o script que os gera
- `post/`: o carrossel exatamente como foi publicado (PDF e uma imagem por página)
- `placar.md`: o veredito no fim do prazo (entra em 26/02/2027)

## Fontes principais

Kinea Investimentos (carta "Um Conto de Natal", dez/2026), BIS, FMI, Goldman Sachs, J.P. Morgan, Jefferies, Forbes Brasil, Itaú BBA via InfoMoney e B3. Lista completa em `fontes.md`.
