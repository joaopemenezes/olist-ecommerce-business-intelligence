
-- Projeto Olist | Business Intelligence.
-- Categorias ausentes foram tratadas no Python.
-- Campos físicos podem conter valores nulos.

CREATE TABLE IF NOT EXISTS olist_bi.dim_produto (
    product_id VARCHAR(32) PRIMARY KEY,
    product_category_name TEXT NOT NULL,
    product_weight_g NUMERIC(12,2),
    product_length_cm NUMERIC(12,2),
    product_height_cm NUMERIC(12,2),
    product_width_cm NUMERIC(12,2)
);
