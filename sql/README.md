
# Scripts SQL — Projeto Olist BI

## Banco de dados
PostgreSQL — schema `olist_bi`.

## Ordem de execução

1. criar_dim_cliente.sql
2. criar_dim_produto.sql
3. criar_dim_vendedor.sql
4. criar_dim_data.sql
5. criar_fato_vendas.sql

## Importação dos dados

Após criar as tabelas, importar os arquivos CSV
da pasta `data/processed` na mesma ordem.

## Criação das VIEWs

Após a importação, executar:

1. vw_indicadores_gerais.sql
2. vw_vendas_mensais.sql
3. vw_vendas_por_estado.sql

## Regras de negócio

- A FatoVendas contém somente itens de pedidos entregues.
- Cada linha representa um item de pedido.
- O valor dos produtos não inclui frete.
- O ticket médio considera pedidos distintos.
- As análises temporais utilizam a data da compra.
