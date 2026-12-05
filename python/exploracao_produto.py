import pandas as pd

# Carregar a tabela de produtos
base_produtos = pd.read_csv(
    "data/raw/olist_products_dataset.csv"
)
# Verificar quantidade de registros e colunas
print("Dimensões:", base_produtos.shape)
print("Produtos duplicados",
      base_produtos["product_id"].duplicated().sum())

# Verificar valores ausentes por coluna
print("Valores nulos por coluna:")
print(base_produtos.isnull().sum())

# Verificar produtos sem categoria
categorias_nulas = base_produtos[
    "product_category_name"
].isnull().sum()
print("Produtos sem categoria:", categorias_nulas)

# Carregar os itens dos pedidos
base_itens = pd.read_csv(
    "data/raw/olist_order_items_dataset.csv"
)
itens_sem_produto = ~base_produtos["product_id"].isin(base_itens["product_id"])
print("Itens sem produto correspodente")
print(itens_sem_produto.sum())

# Integrar itens com categorias dos produtos
itens_categoria = base_itens.merge(
    base_produtos[["product_id", "product_category_name"]],
    on = "product_id",
    how="left",
    validate="many_to_one"
)

# Identificar itens sem categoria
itens_sem_categoria = itens_categoria[
    itens_categoria["product_category_name"].isnull()
]

print("Itens sem categoria:", len(itens_sem_categoria))

print("Valor dos produtos sem categoria: R$",
      round(itens_sem_categoria["price"].sum(),2)
      )

dim_produto = base_produtos.copy()
#Tratar categorias ausentes

dim_produto["product_category_name"] = (
    dim_produto["product_category_name"].fillna("Sem categoria")
)

# Validar o tratamento
print("Categorias nulas:",
      dim_produto["product_category_name"].isnull().sum())
print("Produtos classificados como Sem categoria",
      (dim_produto["product_category_name"] == "Sem categoria").sum())

print("Produtos originais:", len(base_produtos))
print("Produtos na dimensão:", len(dim_produto))

# Verificar a chave da dimensão
print("IDs nulos:", dim_produto["product_id"].isnull().sum())
print("IDs duplicados:",dim_produto["product_id"].duplicated().sum())

print("Produtos originais:", len(base_produtos))
print("Produtos na dimensão:", len(dim_produto))




# Selecionar as colunas da dimensão
dim_produto = dim_produto[
    [
        "product_id",
        "product_category_name",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]
].copy()

# Verificar a nova estrutura
print(dim_produto.shape)
print(dim_produto.columns.tolist())



# Exportar a dimensão tratada

from pathlib import Path

# Criar a pasta caso ela não exista
Path("data/processed").mkdir(parents=True, exist_ok=True)

# Exportar a dimensão
dim_produto.to_csv(
    "data/processed/dim_produto.csv",
    index=False,
    encoding="utf-8"
)

print("DimProduto exportada com sucesso!")

# Ler o arquivo CSV exportado
dim_produto_validacao = pd.read_csv(
    "data/processed/dim_produto.csv"
)

# Comparar a quantidade de registros
print("Registros antes:", len(dim_produto))
print("Registros depois:", len(dim_produto_validacao))

# Verificar categorias ausentes
print(
    "Categorias nulas:",
    dim_produto_validacao["product_category_name"].isnull().sum()
)

# Verificar identificadores duplicados
print(
    "IDs duplicados:",
    dim_produto_validacao["product_id"].duplicated().sum()
    
)



# Criar a dimensão de clientes
dim_cliente = base_clientes[
    [
        "customer_id",
        "customer_unique_id",
        "customer_zip_code_prefix",
        "customer_city",
        "customer_state"
    ]
].copy()

# Verificar a estrutura
print("Dimensões:", dim_cliente.shape)
print("Colunas:", dim_cliente.columns.tolist())




