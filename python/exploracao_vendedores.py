import pandas as pd
# Carregar a tabela de vendedores
base_vendedores = pd.read_csv(
    "data/raw/olist_sellers_dataset (2).csv",
    dtype={"seller_zip_code_prefix": "string"}
)

# Verificar a estrutura
print("Dimensões:", base_vendedores.shape)
print("Colunas:", base_vendedores.columns.tolist())


# Verificar identificadores de vendedores
print("Vendedores:", len(base_vendedores))

print("IDs nulos:",
      base_vendedores["seller_id"].isnull().sum())

print("IDs duplicados:",
      base_vendedores["seller_id"].duplicated().sum())


# Verificar valores ausentes na tabela de vendedores
print("Valores nulos por coluna:")

print(base_vendedores.isnull().sum())


# Verificar prefixos de CEP com tamanho inválido
ceps_invalidos = (base_vendedores["seller_zip_code_prefix"].str.len().
                  ne(5)
                  .sum())

print("CEPs com tamanho inválido:", ceps_invalidos)

# Lista de siglas brasileiras válidas
estados_validos = [
    "AC", "AL", "AP", "AM", "BA", "CE", "DF",
    "ES", "GO", "MA", "MT", "MS", "MG", "PA",
    "PB", "PR", "PE", "PI", "RJ", "RN", "RS",
    "RO", "RR", "SC", "SP", "SE", "TO"
]
estados_invalidos = base_vendedores[ 
    ~base_vendedores["seller_state"].isin(estados_validos)
]
print("Vendedores com estado inválido:", len(estados_invalidos))


# Criar a dimensão de vendedores
dim_vendedor = base_vendedores[
    [
        "seller_id",
        "seller_zip_code_prefix",
        "seller_city",
        "seller_state"
    ]
].copy()

# Verificar a estrutura
print("Dimensões:", dim_vendedor.shape)
print("Colunas:", dim_vendedor.columns.tolist())


# Criar a dimensão de vendedores
dim_vendedor = base_vendedores[
    [
        "seller_id",
        "seller_zip_code_prefix",
        "seller_city",
        "seller_state"
    ]
].copy()

# Verificar a estrutura
print("Dimensões:", dim_vendedor.shape)
print("Colunas:", dim_vendedor.columns.tolist())


# Exportar a dimensão de vendedores
dim_vendedor.to_csv(
    "data/processed/dim_vendedor.csv",
    index=False,
    encoding="utf-8"
)

print("DimVendedor exportada com sucesso!")
print("Dimensões:", dim_vendedor.shape)


# Ler a dimensão exportada
dim_vendedor_validacao = pd.read_csv(
    "data/processed/dim_vendedor.csv",
    dtype={"seller_zip_code_prefix": "string"}
)

# Verificar a integridade
print("Registros exportados:", len(dim_vendedor_validacao))

print("IDs nulos:",
      dim_vendedor_validacao["seller_id"].isnull().sum())

print("IDs duplicados:",
      dim_vendedor_validacao["seller_id"].duplicated().sum())

print("Tipo do CEP:",
      dim_vendedor_validacao["seller_zip_code_prefix"].dtype)



