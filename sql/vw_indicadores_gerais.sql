
-- Projeto Olist | Business Intelligence
-- Objetivo: disponibilizar indicadores gerais
-- Considera somente itens de pedidos entregues.
-- O valor dos produtos não inclui frete.

CREATE OR REPLACE VIEW olist_bi.vw_indicadores_gerais AS

SELECT
    COUNT(DISTINCT order_id) AS total_pedidos,
    COUNT(*) AS total_itens,
    ROUND(SUM(price), 2) AS valor_produtos,
    ROUND(SUM(freight_value), 2) AS valor_frete,
    ROUND(
        SUM(price) /
        NULLIF(COUNT(DISTINCT order_id), 0),
        2
    ) AS ticket_medio

FROM olist_bi.fato_vendas;
