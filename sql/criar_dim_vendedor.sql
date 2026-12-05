
-- Informações geográficas: CEP, cidade e estado.

CREATE TABLE IF NOT EXISTS olist_bi.dim_vendedor (
    seller_id VARCHAR(32) PRIMARY KEY,
    seller_zip_code_prefix VARCHAR(5),
    seller_city TEXT,
    seller_state CHAR(2)
);
