
-- Os valores dos produtos não incluem frete.

CREATE TABLE IF NOT EXISTS olist_bi.fato_vendas (
    order_id VARCHAR(32) NOT NULL,
    order_item_id INTEGER NOT NULL,
    customer_id VARCHAR(32) NOT NULL,
    product_id VARCHAR(32) NOT NULL,
    seller_id VARCHAR(32) NOT NULL,
    data_compra DATE NOT NULL,
    price NUMERIC(12,2) NOT NULL,
    freight_value NUMERIC(12,2) NOT NULL,

    CONSTRAINT pk_fato_vendas
        PRIMARY KEY (order_id, order_item_id),

    CONSTRAINT fk_fato_cliente
        FOREIGN KEY (customer_id)
        REFERENCES olist_bi.dim_cliente(customer_id),

    CONSTRAINT fk_fato_produto
        FOREIGN KEY (product_id)
        REFERENCES olist_bi.dim_produto(product_id),

    CONSTRAINT fk_fato_vendedor
        FOREIGN KEY (seller_id)
        REFERENCES olist_bi.dim_vendedor(seller_id),

    CONSTRAINT fk_fato_data
        FOREIGN KEY (data_compra)
        REFERENCES olist_bi.dim_data(data)
);
