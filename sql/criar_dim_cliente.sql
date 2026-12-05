

-- Objetivo: criar a dimensão de clientes.


CREATE SCHEMA IF NOT EXISTS olist_bi;

CREATE TABLE IF NOT EXISTS olist_bi.dim_cliente (
    customer_id VARCHAR(32) PRIMARY KEY,
    customer_unique_id VARCHAR(32) NOT NULL,
    customer_zip_code_prefix VARCHAR(5),
    customer_city TEXT,
    customer_state CHAR(2)
);
