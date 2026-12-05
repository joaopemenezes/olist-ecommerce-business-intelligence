import pandas as pd 
base_clientes = pd.read_csv("data/raw/olist_customers_dataset.csv", dtype={"customer_zip_code_prefix": "string"})
print(base_clientes.head())

# Quantiade de linhas e colunas 
print(base_clientes.shape)

# Quantidade clientes únicos
print(base_clientes["customer_unique_id"].nunique())

# valores ausentes em cada coluna
print(base_clientes.isnull().sum())

# COntas linha completamente duplicadas
print(base_clientes.duplicated().sum())

#Verificar indetificadoes de clientes duplicados
print(base_clientes["customer_id"].duplicated().sum())

#Tipos colunas 
print(base_clientes.dtypes)

#Contar quantos prefixos de cep não possuem 5 carascetres
ceps_invalidos = (
    base_clientes["customer_zip_code_prefix"].str.len()
    .ne(5)
    .sum()
)
print(ceps_invalidos)
#Mostrar siglas distintas dos estados
print(base_clientes["customer_state"].unique())
#Contar quantas siglas diferentes existem
print(base_clientes["customer_state"].nunique())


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

# Validar a chave da DimCliente
print("Total de registros:", len(dim_cliente))

print("IDs nulos:",
      dim_cliente["customer_id"].isnull().sum())

print("IDs duplicados:",
      dim_cliente["customer_id"].duplicated().sum())




# Exportar a DimCliente
dim_cliente.to_csv(
    "data/processed/dim_cliente.csv",
    index=False,
    encoding="utf-8"
)

print("DimCliente exportada com sucesso!")


# Ler a dimensão exportada
dim_cliente_validacao = pd.read_csv(
    "data/processed/dim_cliente.csv",
    dtype={"customer_zip_code_prefix": "string"}
)

print("Registros exportados:", len(dim_cliente_validacao))

print("IDs duplicados:",
      dim_cliente_validacao["customer_id"].duplicated().sum())

print("IDs nulos:",
      dim_cliente_validacao["customer_id"].isnull().sum())

print("Tipo do CEP:",
      dim_cliente_validacao["customer_zip_code_prefix"].dtype)




