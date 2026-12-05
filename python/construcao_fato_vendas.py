
import pandas as pd

# Carregar os itens dos pedidos
base_itens = pd.read_csv(
    "data/raw/olist_order_items_dataset.csv"
)

# Verificar a granularidade
print("Total de itens:", len(base_itens))

print("Pedidos distintos:",
      base_itens["order_id"].nunique())

print("Chaves duplicadas:",
      base_itens.duplicated(
          subset=["order_id", "order_item_id"]
      ).sum())

# Carregar a tabela de pedidos
base_pedidos = pd.read_csv(
    "data/raw/olist_orders_dataset.csv"
)

# Integrar itens e pedidos
fato_vendas = base_itens.merge(
    base_pedidos[
        [
            "order_id",
            "customer_id",
            "order_status",
            "order_purchase_timestamp"
        ]
    ],
    on="order_id",
    how="left",
    validate="many_to_one"
)

# Verificar a integração
print("Dimensões:", fato_vendas.shape)

print("Pedidos sem correspondência:",
      fato_vendas["customer_id"].isnull().sum())

print("Total de itens após integração:",
      len(fato_vendas))


# Calcular o valor dos produtos por status do pedido
valores_por_status = (
    fato_vendas.groupby("order_status")["price"]
    .sum()
    .sort_values(ascending=False)
)

print("Valor dos produtos por status:")
print(valores_por_status)

# Calcular o valor total de produtos entregues
valor_entregue = fato_vendas.loc[
    fato_vendas["order_status"] == "delivered",
    "price"
].sum()

print("Valor dos produtos entregues: R$",
      round(valor_entregue, 2))


# Selecionar apenas itens de pedidos entregues
fato_vendas_entregues = fato_vendas[
    fato_vendas["order_status"] == "delivered"
].copy()

# Validar a tabela filtrada
print("Quantidade de itens:",
      len(fato_vendas_entregues))

print("Pedidos distintos:",
      fato_vendas_entregues["order_id"].nunique())

print("Valor dos produtos: R$",
      round(fato_vendas_entregues["price"].sum(), 2))


# Converter a data da compra
fato_vendas_entregues["data_compra"] = pd.to_datetime(
    fato_vendas_entregues["order_purchase_timestamp"],
    errors="coerce"
).dt.normalize()

# Validar a nova coluna
print("Datas nulas:",
      fato_vendas_entregues["data_compra"].isnull().sum())

print("Primeira compra:",
      fato_vendas_entregues["data_compra"].min())

print("Última compra:",
      fato_vendas_entregues["data_compra"].max())

print(fato_vendas_entregues[
    ["order_id", "data_compra"]
].head())

print("Datas nulas:", fato_vendas_entregues["data_compra"].isnull().sum())

print("Primeira compra:", fato_vendas_entregues["data_compra"].min())

print("Última compra:", fato_vendas_entregues["data_compra"].max())


# Carregar a dimensão de datas
dim_data = pd.read_csv(
    "data/processed/dim_data.csv",
    parse_dates=["data"]
)

# Verificar datas sem correspondência
datas_sem_correspondencia = (
    ~fato_vendas_entregues["data_compra"].isin(dim_data["data"])
).sum()

print("Datas sem correspondência:",
      datas_sem_correspondencia)

print("Datas duplicadas na DimData:",
      dim_data["data"].duplicated().sum())


# Carregar a dimensão de clientes
dim_cliente = pd.read_csv(
    "data/processed/dim_cliente.csv",
    dtype={"customer_zip_code_prefix": "string"}
)

# Verificar clientes sem correspondência
clientes_sem_correspondencia = (
    ~fato_vendas_entregues["customer_id"].isin(
        dim_cliente["customer_id"]
    )
).sum()

print("Clientes sem correspondência:",
      clientes_sem_correspondencia)

print("IDs duplicados na DimCliente:",
      dim_cliente["customer_id"].duplicated().sum())

# Carregar a dimensão de produtos
dim_produto = pd.read_csv(
    "data/processed/dim_produto.csv"
)

# Verificar produtos sem correspondência
produtos_sem_correspondencia = (
    ~fato_vendas_entregues["product_id"].isin(
        dim_produto["product_id"]
    )
).sum()

print("Produtos sem correspondência:",
      produtos_sem_correspondencia)

print("IDs duplicados na DimProduto:",
      dim_produto["product_id"].duplicated().sum())


# Carregar a dimensão de vendedores
dim_vendedor = pd.read_csv(
    "data/processed/dim_vendedor.csv",
    dtype={"seller_zip_code_prefix": "string"}
)

# Verificar vendedores sem correspondência
vendedores_sem_correspondencia = (
    ~fato_vendas_entregues["seller_id"].isin(
        dim_vendedor["seller_id"]
    )
).sum()

print("Vendedores sem correspondência:",
      vendedores_sem_correspondencia)

print("IDs duplicados na DimVendedor:",
      dim_vendedor["seller_id"].duplicated().sum())


# Selecionar as colunas da tabela fato
fato_vendas_final = fato_vendas_entregues[
    [
        "order_id",
        "order_item_id",
        "customer_id",
        "product_id",
        "seller_id",
        "data_compra",
        "price",
        "freight_value"
    ]
].copy()

# Verificar a estrutura
print("Dimensões:", fato_vendas_final.shape)
print("Colunas:", fato_vendas_final.columns.tolist())
print(fato_vendas_final.head())


# Validar a tabela fato final
print("Quantidade de itens:", len(fato_vendas_final))

print("Chaves duplicadas:",
      fato_vendas_final.duplicated(
          subset=["order_id", "order_item_id"]
      ).sum())

print("Valores nulos em preço:",
      fato_vendas_final["price"].isnull().sum())

print("Valores nulos em frete:",
      fato_vendas_final["freight_value"].isnull().sum())

print("Total dos produtos: R$",
      round(fato_vendas_final["price"].sum(), 2))

print("Total do frete: R$",
      round(fato_vendas_final["freight_value"].sum(), 2))


# Exportar a tabela fato
fato_vendas_final.to_csv(
    "data/processed/fato_vendas.csv",
    index=False,
    encoding="utf-8",
    date_format="%Y-%m-%d"
)

print("FatoVendas exportada com sucesso!")
print("Dimensões:", fato_vendas_final.shape)

# Ler o arquivo exportado
fato_validacao = pd.read_csv(
    "data/processed/fato_vendas.csv",
    parse_dates=["data_compra"]
)

# Verificar a integridade
print("Dimensões:", fato_validacao.shape)

print("Chaves duplicadas:",
      fato_validacao.duplicated(
          subset=["order_id", "order_item_id"]
      ).sum())

print("Datas nulas:",
      fato_validacao["data_compra"].isnull().sum())

print("Total dos produtos: R$",
      round(fato_validacao["price"].sum(), 2))

print("Total do frete: R$",
      round(fato_validacao["freight_value"].sum(), 2))

