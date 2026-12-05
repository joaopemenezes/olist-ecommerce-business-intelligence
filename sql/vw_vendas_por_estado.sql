
-- Projeto Olist | Business Intelligence
-- Objetivo: analisar vendas por estado do cliente.
-- Considera somente pedidos entregues.
-- O valor dos produtos não inclui frete.

CREATE OR REPLACE VIEW olist_bi.vw_vendas_por_estado AS

SELECT
    c.customer_state AS estado,

    COUNT(DISTINCT f.order_id) AS total_pedidos,

    ROUND(SUM(f.price), 2) AS valor_produtos,

    ROUND(SUM(f.freight_value), 2) AS valor_frete,

    ROUND(
        SUM(f.price) /
        NULLIF(COUNT(DISTINCT f.order_id), 0),
        2
    ) AS ticket_medio

FROM olist_bi.fato_vendas f

INNER JOIN olist_bi.dim_cliente c
    ON f.customer_id = c.customer_id

GROUP BY c.customer_state;
