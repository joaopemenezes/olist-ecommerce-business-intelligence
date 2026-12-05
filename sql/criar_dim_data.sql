-- Permite análises por ano, mês, trimestre e dia.

CREATE TABLE IF NOT EXISTS olist_bi.dim_data (
    data DATE PRIMARY KEY,
    ano INTEGER NOT NULL,
    mes INTEGER NOT NULL,
    nome_mes VARCHAR(20),
    trimestre INTEGER NOT NULL,
    dia_semana INTEGER NOT NULL,
    nome_dia_semana VARCHAR(20),
    fim_semana BOOLEAN NOT NULL,
    ano_mes CHAR(7) NOT NULL
);