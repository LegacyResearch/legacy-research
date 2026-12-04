# O ouroboros da IA e a fuga pela bolsa brasileira

**Tese do mês · Legacy Research · Dezembro de 2026**

> Material de estudo de um laboratório de universitários. Não é recomendação de investimento.

## Resumo

A inteligência artificial virou um ouroboros, a cobra que come o próprio rabo: a Nvidia financia quem compra os chips dela, e esse dinheiro volta como receita da própria Nvidia. As big techs já gastam mais do que geram de caixa para sustentar esse ciclo.

Quem investe em S&P 500, Nasdaq ou BDRs de big tech está, sem perceber, dentro dessa cobra. A bolsa brasileira tem quase nenhuma empresa de tecnologia, então funciona como uma rota de fuga. Mas essa fuga tem pedágio: o risco fiscal e a desaceleração da economia brasileira.

## A tese

Se a bolha da IA continuar esvaziando devagar, sem virar crise, a bolsa brasileira vai render mais do que a Nasdaq nos próximos três meses, medida em dólar.

## Prazo

- **Início (marco zero):** [DATA DO POST]
- **Fim (placar final):** 26/02/2027, último pregão de fevereiro

## Como medimos

- **Bolsa brasileira:** Ibovespa convertido em dólar (pontos do Ibovespa divididos pelo dólar do dia). Usamos em dólar porque é assim que o investidor estrangeiro, quem tenta fugir da cobra, enxerga o retorno.
- **Bolsa americana:** índice Nasdaq Composite.
- **Dólar:** dólar comercial, fechamento do dia.
- Todos os valores são de fechamento.

## Regras do veredito

Escritas antes do resultado e não mudam depois.

| Resultado | Condição no dia 26/02/2027 |
| --- | --- |
| Acertou | O Ibovespa em dólar rendeu mais que a Nasdaq desde o marco zero **e** o dólar está abaixo de R$ 5,60 |
| Acertou em parte | Só uma das duas condições aconteceu |
| Errou | Nenhuma das duas aconteceu |

### A tese é encerrada antes do prazo, como erro, se:

1. O dólar fechar acima de R$ 5,90 em qualquer dia; ou
2. O Ibovespa em dólar e a Nasdaq caírem, os dois, mais de 10% desde o marco zero.

## Marco zero

Foto do mercado no dia da publicação. Os dados completos estão em `dados/marco_zero.csv`.

| Indicador | Valor |
| --- | --- |
| Ibovespa | [preencher] pontos |
| Dólar | R$ [preencher] |
| Ibovespa em dólar | [preencher] |
| Nasdaq Composite | [preencher] pontos |
| Fluxo estrangeiro na B3 no mês anterior | R$ [preencher] |

## Acompanhamento

| Etapa | Data | Status |
| --- | --- | --- |
| Marco zero | [DATA DO POST] | Publicado |
| Checkpoint 1 | +30 dias | Aguardando |
| Checkpoint 2 | +60 dias | Aguardando |
| Placar final | 26/02/2027 | Aguardando |

Os números de cada checkpoint ficam em `dados/checkpoints.csv`, e o resultado final em `placar.md`.

## O que tem nesta pasta

- `README.md`: este arquivo, com a tese e as regras
- `metodo.md`: detalhes de como os números são coletados
- `fontes.md`: todas as fontes, com links
- `dados/`: os números usados, em CSV
- `post/`: o carrossel exatamente como foi publicado
- `placar.md`: o veredito no fim do prazo

## Fontes principais

Kinea Investimentos (carta "Um Conto de Natal", dez/2026), Forbes Brasil, Itaú BBA via InfoMoney, B3 e Banco Central. Lista completa em `fontes.md`.
