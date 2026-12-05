# Análise de Dados de E-commerce — Olist

Projeto de Business Intelligence | Python • PostgreSQL • SQL • Power BI

## Sobre o projeto

Este projeto apresenta uma análise de dados do e-commerce brasileiro Olist, utilizando Python, PostgreSQL e Power BI para transformar dados transacionais em indicadores e informações de negócio.

O trabalho contempla exploração, tratamento e validação dos dados, construção de um modelo dimensional, análises SQL e desenvolvimento de um dashboard interativo.

O objetivo é compreender o comportamento das vendas, identificar diferenças regionais, analisar categorias de produtos e investigar períodos de maior atividade comercial.

## Base de dados

Fonte: [Brazilian E-Commerce Public Dataset by Olist — Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

O conjunto original disponibiliza informações de pedidos, clientes, produtos, vendedores, pagamentos, avaliações e entregas.

Para este projeto, foi construída uma base analítica considerando apenas itens de pedidos com status delivered.

**Período das compras analisadas: setembro de 2016 a agosto de 2018.

Regra financeira: o valor dos produtos corresponde à soma de price, sem incluir o frete.

## Tecnologias utilizadas

| Tecnologia | Aplicação |

 Python - Exploração, tratamento, validação e preparação dos dados |
 Pandas - Manipulação e análise de tabelas |
 PostgreSQL - Armazenamento e modelagem relacional |
 SQL - Consultas, agregações, validações e análises |
 Power BI - Modelagem semântica e visualização de dados |
 DAX - Desenvolvimento de medidas e indicadores |
 Power Query - Conexão e preparação de dados para o relatório |
 GitHub - Organização e apresentação do projeto |

#Metodologia

###  Exploração e preparação

Os arquivos CSV foram analisados em Python para compreender sua estrutura e verificar a consistência dos registros.

As verificações incluíram identificação de pedidos distintos, análise de relacionamentos, conferência de registros correspondentes e reconciliação de valores financeiros.

### Construção do modelo dimensional

Foi desenvolvido um modelo em estrela contendo uma tabela fato e quatro dimensões.

| Tabela | Finalidade |

fato_venda - Itens dos pedidos entregues e valores financeiros |
dim_cliente - Informações dos clientes e localização geográfica |
dim_produto - Produtos e categorias |
dim_vendedor - Identificação dos vendedores |
dim_data - Organização das análises temporais |

A tabela fato contém 110.197 registros de itens, correspondentes a 96.478 pedidos distintos.

### Análises em PostgreSQL

Foram desenvolvidas consultas SQL para investigar:

- Indicadores gerais de vendas.
- Evolução mensal do valor dos produtos.
- Distribuição geográfica das compras.
- Ranking de categorias.
- Ticket médio por estado.
- Participação regional no valor total.
- Comportamento das compras durante a Black Friday.

Também foram criadas consultas e visualizações de apoio à conferência dos resultados.

###  Desenvolvimento no Power BI

O dashboard utiliza um modelo dimensional com relacionamentos entre fatos e dimensões e medidas DAX para calcular os principais indicadores.

A página Visão Geral apresenta cinco indicadores, evolução mensal do valor dos produtos, ranking de estados e ranking de categorias.

Os visuais permitem explorar os resultados por estado e ano.

###  Validação

Os principais resultados foram comparados entre Python, PostgreSQL e Power BI.

Também foram realizados testes de interatividade, incluindo a seleção de São Paulo e a conferência do ranking regional de categorias.

## Principais indicadores

 Indicador  Resultado 

Valor dos produtos : R$ 13.221.498,11 
Pedidos entregues : 96.478 
Itens vendidos: 110.197 
Ticket médio :R$ 137,04 
Valor do frete: R$ 2.198.275,64 

## Principais insights

### Concentração geográfica

São Paulo representa aproximadamente 38,3% do valor nacional dos produtos analisados, com R$ 5,07 milhões.

### Categorias de produtos

Beleza e saúde lidera o ranking nacional, com aproximadamente R$ 1,23 milhão.

Em São Paulo, entretanto, Cama, mesa e banhoocupa a primeira posição, com aproximadamente R$ 472 mil.

Esse resultado demonstra a importância de analisar o desempenho por região, além dos indicadores nacionais.

### Black Friday de 2017

As compras realizadas em 24 de novembro de 2017 e posteriormente entregues representaram 15,18% do valor dos produtos de novembro.

Foram identificados 1.147 pedidos entregues com data de compra nesse dia.

### Frete

O valor total do frete foi de aproximadamente R$ 2,20 milhões, equivalente a 16,6% do valor dos produtos.

O frete analisado representa o valor registrado nas transações, não o custo logístico da operação.

## Dashboard Power BI

O relatório desenvolvido apresenta:

- Indicadores financeiros e operacionais.
- Evolução mensal das compras.
- Top 10 estados por valor dos produtos.
- Top 10 categorias.
- Segmentações por estado e ano.
- Interações entre gráficos e indicadores.
Arquivo do relatório: powerbi/Olist_BI_Dashboard.pbix
![Dashboard Olist - Visão Geral](docs/dashboard_visao_geral.png)
## Estrutura do projeto

 Pasta ou arquivo | Conteúdo 

data/raw/ - Arquivos originais 
data/processed - Dados preparados 
python - Scripts de exploração, tratamento e preparação 
 sql - Consultas SQL e documentação 
powerbi -  Relatório Power BI 
docs -  Documentação e insights de negócio 
README.md - Apresentação geral do projeto 

## Como reproduzir

1. Obtenha os dados originais na fonte indicada.
2. Consulte os scripts Python para compreender a exploração e preparação das tabelas.
3. Prepare um ambiente PostgreSQL e utilize os scripts SQL do projeto.
4. Abra o arquivo .pbix no Power BI Desktop.
5. Configure a conexão com o banco PostgreSQL do seu ambiente e atualize os dados.

A execução depende de um ambiente local configurado e das permissões necessárias para acessar o banco de dados.

## Limitações

- A análise considera exclusivamente pedidos entregues.
- Os resultados são organizados pela data da compra.
- O valor dos produtos exclui o frete.
- Não foram considerados custos, impostos ou margens de lucro.
- A cobertura temporal é parcial em 2016 e 2018.
- As análises são descritivas e não demonstram relações causais.

## Conclusão

O projeto demonstra a aplicação prática de um fluxo de análise de dados, desde a exploração e preparação em Python até a construção de indicadores e visualizações no Power BI.

As análises permitiram identificar padrões comerciais, concentração geográfica, diferenças regionais entre categorias e comportamento das compras durante a Black Friday.

A integração entre Python, SQL, PostgreSQL e Power BI permitiu construir uma solução analítica com indicadores validados e informações aplicáveis ao contexto de negócio.
