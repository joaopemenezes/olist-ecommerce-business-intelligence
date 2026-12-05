
# Insights de Negócio — Projeto Olist

## 1. Diferenças regionais no desempenho das categorias

### Contexto
Análise do valor dos produtos de pedidos entregues,
considerando o estado do cliente e excluindo o frete.

### Resultados

No cenário nacional, a categoria `beleza_saude`
apresentou o maior valor de produtos:
R$ 1.233.131,72.

Entretanto, no estado de São Paulo, a categoria
`cama_mesa_banho` assumiu a liderança:

- Cama, mesa e banho: R$ 472.238,07
- Beleza e saúde: R$ 453.916,48
- Relógios e presentes: R$ 421.546,60
- Esporte e lazer: R$ 375.044,87

### Conclusão

O ranking de categorias varia conforme a região
analisada. Portanto, avaliar apenas os resultados
nacionais pode ocultar diferenças importantes
no desempenho regional dos produtos.

### Aplicação de negócio

A análise regional pode apoiar decisões de
planejamento comercial, priorização de categorias
e definição de estratégias por mercado.


## 2. Concentração geográfica em São Paulo

### Contexto
Análise da participação dos estados no valor dos
produtos de pedidos entregues, excluindo o frete.

### Resultados
- Valor nacional: R$ 13.221.498,11
- Valor em São Paulo: R$ 5.067.633,16
- Participação de São Paulo: aproximadamente 38,3%

### Conclusão
São Paulo apresenta uma participação expressiva
no valor total dos produtos entregues, concentrando
aproximadamente 38,3% do resultado nacional.

### Aplicação de negócio
Essa concentração pode orientar análises mais
detalhadas sobre demanda regional, distribuição
geográfica e oportunidades de diversificação
de mercados.

Os resultados, isoladamente, não demonstram
a causa dessa concentração.


## 3. Impacto da Black Friday de 2017

### Contexto
Análise dos pedidos entregues, agrupados pela
data da compra, considerando apenas o valor
dos produtos, sem frete.

### Resultados
- Valor dos produtos em novembro: R$ 987.765,37
- Valor na Black Friday: R$ 149.916,58
- Participação no valor mensal: 15,18%
- Pedidos da Black Friday: 1.147

### Conclusão
A Black Friday de 24/11/2017 concentrou
15,18% do valor dos produtos de todo o mês
de novembro, demonstrando a relevância
comercial dessa data no período analisado.

### Aplicação de negócio
Esse resultado pode apoiar o planejamento
de estoque, logística e capacidade operacional
para períodos promocionais.

A análise demonstra concentração das compras
na data, mas não comprova que a promoção
causou aumento nas vendas.

### Relevância financeira do frete

Resultados

Valor total dos produtos: R$ 13.221.498,11.

Valor total do frete: R$ 2.198.275,64.

Valor do frete equivalente a aproximadamente 16,6% do valor dos produtos.

Conclusão

O frete representa um componente financeiro relevante nas transações analisadas.

Entretanto, o valor cobrado pelo frete não deve ser confundido com o custo logístico efetivamente suportado pelas empresas.

Aplicação de negócio

A análise pode apoiar investigações adicionais sobre diferenças regionais de frete, ticket médio e condições comerciais.

Para avaliar rentabilidade logística, seriam necessários dados de custos não disponíveis neste estudo.

## elevância financeira do frete

Resultados

Valor total dos produtos: R$ 13.221.498,11.

Valor total do frete: R$ 2.198.275,64.

Valor do frete equivalente a aproximadamente 16,6% do valor dos produtos.

Conclusão

O frete representa um componente financeiro relevante nas transações analisadas.

Entretanto, o valor cobrado pelo frete não deve ser confundido com o custo logístico efetivamente suportado pelas empresas.

Aplicação de negócio

A análise pode apoiar investigações adicionais sobre diferenças regionais de frete, ticket médio e condições comerciais.

Para avaliar rentabilidade logística, seriam necessários dados de custos não disponíveis neste estudo.

### Evolução temporal das compras

Resultados

O dashboard permite acompanhar mensalmente o valor dos produtos de pedidos entregues, utilizando a data original da compra.

Em novembro de 2017, o valor registrado foi de R$ 987.765,37.

Conclusão

A análise mensal permite observar oscilações no volume financeiro das compras e investigar períodos de maior concentração.

A ocorrência da Black Friday em novembro de 2017 é um exemplo de evento relevante para essa investigação.

Aplicação de negócio

O acompanhamento temporal pode apoiar planejamento comercial, identificação de sazonalidade e preparação para períodos de maior demanda.

Como o conjunto de dados não cobre integralmente todos os anos, comparações anuais precisam considerar períodos equivalentes.

elevância financeira do frete

Resultados

Valor total dos produtos: R$ 13.221.498,11.

Valor total do frete: R$ 2.198.275,64.

Valor do frete equivalente a aproximadamente 16,6% do valor dos produtos.

Conclusão

O frete representa um componente financeiro relevante nas transações analisadas.

Entretanto, o valor cobrado pelo frete não deve ser confundido com o custo logístico efetivamente suportado pelas empresas.

Aplicação de negócio

A análise pode apoiar investigações adicionais sobre diferenças regionais de frete, ticket médio e condições comerciais.

Para avaliar rentabilidade logística, seriam necessários dados de custos não disponíveis neste estudo.

8. Evolução temporal das compras

Resultados

O dashboard permite acompanhar mensalmente o valor dos produtos de pedidos entregues, utilizando a data original da compra.

Em novembro de 2017, o valor registrado foi de R$ 987.765,37.

Conclusão

A análise mensal permite observar oscilações no volume financeiro das compras e investigar períodos de maior concentração.

A ocorrência da Black Friday em novembro de 2017 é um exemplo de evento relevante para essa investigação.

Aplicação de negócio

O acompanhamento temporal pode apoiar planejamento comercial, identificação de sazonalidade e preparação para períodos de maior demanda.

Como o conjunto de dados não cobre integralmente todos os anos, comparações anuais precisam considerar períodos equivalentes.

### Validação e confiabilidade dos resultados

Durante o desenvolvimento, foram realizadas verificações de qualidade e consistência, incluindo:

Conferência de registros e identificadores.

Identificação de pedidos distintos e itens por pedido.

Validação dos relacionamentos entre fatos e dimensões.

Comparação dos totais financeiros calculados em Python, PostgreSQL e Power BI.

Conferência de indicadores filtrados por estado.

Comparação dos rankings de categorias entre SQL e Power BI.

Verificação da propagação de filtros no modelo dimensional.

Os valores de São Paulo e os rankings de categorias foram comparados entre PostgreSQL e Power BI, apresentando resultados consistentes nos testes realizados.


### Recomendações de negócio

Com base nos resultados observados, destacam-se quatro possíveis linhas de investigação e atuação:

Monitoramento regional: acompanhar o desempenho de São Paulo e investigar oportunidades em outros estados.

Estratégia por categoria: utilizar rankings regionais, além dos nacionais, para subsidiar decisões comerciais.

Planejamento de datas promocionais: considerar a concentração de compras observada na Black Friday ao planejar operações.

Análise logística: aprofundar o estudo do frete por região, categoria e perfil de pedido.

Essas recomendações são possibilidades de utilização dos resultados, não conclusões sobre causas ou garantias de melhoria de desempenho.

Recomendações de negócio

Com base nos resultados observados, destacam-se quatro possíveis linhas de investigação e atuação:

Monitoramento regional: acompanhar o desempenho de São Paulo e investigar oportunidades em outros estados.

Estratégia por categoria: utilizar rankings regionais, além dos nacionais, para subsidiar decisões comerciais.

Planejamento de datas promocionais: considerar a concentração de compras observada na Black Friday ao planejar operações.

Análise logística: aprofundar o estudo do frete por região, categoria e perfil de pedido.

Essas recomendações são possibilidades de utilização dos resultados, não conclusões sobre causas ou garantias de melhoria de desempenho.

### Limitações da análise

Foram considerados apenas pedidos com status de entrega concluída.

A referência temporal é a data da compra, não a data de entrega.

O valor dos produtos não inclui frete.

Não foram analisados custos, impostos, margens ou lucro.

O conjunto histórico possui cobertura parcial em 2016 e 2018.

Os resultados descrevem o período estudado e não devem ser automaticamente generalizados para o desempenho atual da empresa.

Relações observadas nos dados não demonstram causalidad


### Conclusão geral

O projeto Olist integrou Python, PostgreSQL e Power BI para transformar dados transacionais em informações gerenciais.

As análises permitiram identificar concentração geográfica, diferenças regionais no desempenho das categorias, relevância das compras realizadas na Black Friday e participação financeira do frete.

A utilização de um modelo dimensional, medidas DAX e consultas SQL possibilitou construir indicadores consistentes e um dashboard interativo.

O principal resultado do projeto é a demonstração de um processo de análise de dados que abrange preparação, modelagem, validação, visualização e interpretação de resultados para apoiar decisões de negócio.