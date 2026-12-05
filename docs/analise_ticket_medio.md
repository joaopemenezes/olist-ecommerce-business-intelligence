
#Análise do Ticket Médio — Paraíba

## Objetivo
Investigar o ticket médio elevado dos pedidos entregues
na Paraíba utilizando a base Olist.

# Metodologia
- Ferramenta: Python e Pandas.
- Filtro: pedidos classificados como delivered.
- Indicador: soma dos preços dos produtos por pedido.
- Frete: não incluído.
- Método estatístico: IQR (Intervalo Interquartil).

## Rresultados
- Pedidos analisados: 517
- Ticket médio: R$ 217,77
- Mediana: R$ 110,32
- Limite superior IQR: R$ 459,02
- Pedidos acima do limite: 53
- Participação desses pedidos no valor total: 47,74%
- Ticket médio dos demais 464 pedidos: R$ 126,80

## Conclusão
O ticket médio da Paraíba é fortemente influenciado
por uma parcela relativamente pequena de pedidos
de alto valor.

A análise não demonstra que esses pedidos sejam
incorretos e não justifica sua exclusão do indicador
principal.

## Limitações
- A base não contém todos os custos necessários
  para calcular lucro.
- O método IQR identifica valores estatisticamente
  atípicos, não necessariamente erros.
- Os resultados representam dados históricos da Olist.
