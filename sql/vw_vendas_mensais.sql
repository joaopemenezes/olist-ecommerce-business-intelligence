
-- Projeto Olist | Business Intelligence
-- Objetivo: analisar a evolução mensal das vendas.
-- Considera apenas pedidos entregues.
-- Agrupamento pela data da compra.
-- Valor dos produtos não inclui frete.

CREATE OR REPLACE VIEW olist_bi.vw_vendas_mensais AS

SELECT
    d.ano_mes,

    COUNT(DISTINCT f.order_id) AS total_pedidos,

    ROUND(SUM(f.price), 2) AS valor_produtos,

    ROUND(SUM(f.freight_value), 2) AS valor_frete,

    ROUND(
        SUM(f.price) /
        NULLIF(COUNT(DISTINCT f.order_id), 0),
        2
    ) AS ticket_medio

FROM olist_bi.fato_vendas f

INNER JOIN olist_bi.dim_data d
    ON f.data_compra = d.data

GROUP BY d.ano_mes;
