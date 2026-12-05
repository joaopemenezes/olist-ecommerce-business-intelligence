import pandas as pd 
base_pedidos = pd.read_csv("data/raw/olist_orders_dataset.csv")
#Verificando tipo das colunas
print(base_pedidos.dtypes)
# Converter a data da compra para datetime
base_pedidos["order_purchase_timestamp"] = pd.to_datetime(base_pedidos["order_purchase_timestamp"], errors= "coerce")

print("Primeira compra:",
      base_pedidos["order_purchase_timestamp"].min())
print("Última compra:",
      base_pedidos["order_purchase_timestamp"].max())

print(
    "Datas inválidas:",
    base_pedidos["order_purchase_timestamp"].isnull().sum()
)

# Identificar os limites do calendário
data_inicio = base_pedidos["order_purchase_timestamp"].min().normalize()
data_fim = base_pedidos["order_purchase_timestamp"].max().normalize()

# Criar uma sequência diária de datas
calendario = pd.date_range(
    start= data_inicio,
    end= data_fim,
    freq= "D"
)

print("Quantidade de datas:", len(calendario))
print("Primeira data:", calendario.min())
print("Última data:", calendario.max())

# Criar a dimensão de datas
dim_data = pd.DataFrame({
    "data": calendario
})

# Verificar a estrutura
print("Dimensões:", dim_data.shape)
print("Colunas:", dim_data.columns.tolist())
print(dim_data.head())
dim_data["ano"] = dim_data["data"].dt.year
# Verificar o resultado
print(dim_data.head())
# Verificar os anos existentes
print("Anos:", dim_data["ano"].unique())

# Extrair o número do mês
dim_data["mes"] = dim_data["data"].dt.month
# Visualizar o resultado
print(dim_data.head())
# Identificar os meses existentes
print("Meses:", dim_data["mes"].unique())

# Lista com os nomes dos meses
nomes_meses = [
    "Janeiro", "Fevereiro", "Março", "Abril",
    "Maio", "Junho", "Julho", "Agosto",
    "Setembro", "Outubro", "Novembro", "Dezembro"
]


# Criar a coluna com o nome do mês
dim_data["nome_mes"] = dim_data["mes"].apply(lambda mes: nomes_meses[mes - 1])
# Visualizar o resultado
print(dim_data.head())

dim_data["trimestre"] = dim_data["data"].dt.quarter
# Visualizar as cinco primeiras linhas
print(dim_data.head())

# Identificar os trimestres existentes
print("Trimestres:", dim_data["trimestre"].unique()) 

# Identificar o número do dia da semana
dim_data["dia_semana"] = dim_data["data"].dt.dayofweek

# Visualizar o resultado
print(dim_data.head())

# Verificar os dias identificados
print("Dias da semana:", dim_data["dia_semana"].unique())

# Nomes dos dias da semana
nomes_dias = [
    "Segunda-feira",
    "Terça-feira",
    "Quarta-feira",
    "Quinta-feira",
    "Sexta-feira",
    "Sábado",
    "Domingo"
]
# Criar coluna com o nome do dia
dim_data["nome_dia_semana"] = dim_data["dia_semana"].apply(lambda diasemana: nomes_dias[diasemana] )

# Visualizar o resultado
print(dim_data.head())

# Identificar sábados e domingos
dim_data["fim_semana"] = dim_data["dia_semana"].isin([5,6])
# Visualizar o resultado
print(dim_data.head(8))
# Contar os dias de cada categoria
print(dim_data["fim_semana"].value_counts())

dim_data["ano_mes"] = dim_data["data"].dt.strftime("%Y-%m")
# Visualizar os primeiros períodos distintos
print(dim_data["ano_mes"].drop_duplicates().head(10))
print("Quantidade de meses:",
      dim_data["ano_mes"].nunique())


# Validar a DimData
print("Quantidade de registros:", len(dim_data))

print("Datas duplicadas:",
      dim_data["data"].duplicated().sum())

print("Datas nulas:",
      dim_data["data"].isnull().sum())

print("Dimensões:", dim_data.shape)


# Exportar a dimensão de datas
dim_data.to_csv(
    "data/processed/dim_data.csv",
    index=False,
    encoding="utf-8",
    date_format="%Y-%m-%d"
)

print("DimData exportada com sucesso!")
print("Dimensões:", dim_data.shape)


# Ler o arquivo exportado
dim_data_validacao = pd.read_csv(
    "data/processed/dim_data.csv",
    parse_dates=["data"]
)

# Verificar a integridade
print("Registros:", len(dim_data_validacao))

print("Datas duplicadas:",
      dim_data_validacao["data"].duplicated().sum())

print("Datas nulas:",
      dim_data_validacao["data"].isnull().sum())

print("Dimensões:", dim_data_validacao.shape)

print("Primeira data:", dim_data_validacao["data"].min())
print("Última data:", dim_data_validacao["data"].max())





