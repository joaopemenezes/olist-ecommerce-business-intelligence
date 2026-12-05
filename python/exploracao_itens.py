import pandas as pd
# Carregar os itens dos pedidos
base_itens = pd.read_csv(
    "data/raw/olist_order_items_dataset.csv"
)
# Carregar a tabela de pedidos
base_pedidos_item = pd.read_csv(
    "data/raw/olist_orders_dataset.csv"
)


# Verificar dimensões e colunas
print(base_itens.shape)
print("tabela base_pedido", base_pedidos_item.columns.tolist())
print(base_itens.columns.tolist())
# Quantidade total de itens
print("Total de itens", len(base_itens))
print("Pedidos distintos", base_itens["order_id"].nunique())
itens_sem_pedido = ~base_itens["order_id"].isin(
    base_pedidos_item["order_id"]
)
print("Itens sem pedido correspondente:")
print(itens_sem_pedido.sum())


# Identificar pedidos sem itens associados
pedidos_sem_itens = base_pedidos_item[ 
    ~base_pedidos_item["order_id"].isin(base_itens["order_id"])
]

print("Quantidade de pedidos sem itens:")
print(len(pedidos_sem_itens))

# Contar os status dos pedidos sem itens
print(pedidos_sem_itens["order_status"].value_counts())

# Selecionar pedidos faturados ou enviados sem itens
pedidos_investigar = pedidos_sem_itens[
    pedidos_sem_itens["order_status"].isin(
        ["invoiced", "shipped"]
    )
]
print(
    pedidos_investigar[[
        "order_id",
            "order_status",
            "order_purchase_timestamp",
            "order_delivered_carrier_date"
    ]].to_string(index = False)
)

# Começar a análise financeira
print("tipos de dado:")
print(base_itens["price"].dtype)

#Verificar valores nulos em preços
print("Preços nulos:")
print(base_itens["price"].isnull().sum())

# Calcular a receita dos produtos sem frete
receita_produtos = base_itens["price"].sum()
print("Receita:", round(receita_produtos,2))
# Identificar preços iguais a zero ou negativos
precos_invalidos = base_itens[base_itens["price"] <= 0]
print("Preços iguais a zero ou negativos:")
print(len(precos_invalidos))

# Relacionar itens com os pedidos
itens_pedidos = base_itens.merge(
    base_pedidos_item[
        ["order_id", "order_status"]
    ],
    on = "order_id",
    how= "left",
    validate="many_to_one"
)
print(itens_pedidos.shape)
print("Itens sem status:")
# Verificar itens sem status após o merge
print(itens_pedidos["order_status"].isnull().sum())

# Filtrar itens de pedidos entregues
itens_entregue = itens_pedidos[
itens_pedidos["order_status"] == "delivered"]
valor_entregue = itens_entregue["price"].sum()
#quantidade entregues
print("Quantidade itens", len(itens_entregue))
#Valor total entregue
print("Valor dos produtos entregues: R$", round(valor_entregue,2))

# Calcular o valor dos produtos por status
valor_por_status = (
    itens_pedidos.groupby("order_status")["price"].sum()
    .sort_values(ascending= False)
)
print(round(valor_por_status.round(2)))

#Conciliar os valores financeiros \ Total de produtos na tabela original
total_original = base_itens["price"].sum()

# Total de produtos agrupados por status
total_agrupado = valor_por_status.sum()

diferenca = total_original - total_agrupado

# Função para formatação pra reias
def reais(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

print(f"Total original: R$ {reais(total_original)}")
print(f"Total agrupado: R${reais(total_agrupado)}")
print(f"Diferença de valores: R${reais(diferenca)}")
itens_clientes = itens_pedidos.merge(
    base_pedidos_item[["order_id", "customer_id"]],
    on="order_id",
    how= "left",
    validate= "many_to_one")
print(itens_clientes.shape)
print("Itens sem cliente:")
print(itens_clientes["customer_id"].isnull().sum())

# Carregar a tabela de clientes
base_clientes = pd.read_csv(
    "data/raw/olist_customers_dataset.csv"
)


# Acrescentar o estado dos clientes
itens_regioes = itens_clientes.merge(
    base_clientes[["customer_id", "customer_state"]],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

print("Dimensões:", itens_regioes.shape)

print("Itens sem estado:")
print(itens_regioes["customer_state"].isnull().sum())

# Filtrar itens de pedidos entregues
itens_entregue_estados = itens_regioes[
        itens_regioes["order_status"] == "delivered"
]
# Calcular o valor dos produtos por estado
valor_por_estado = (
    itens_entregue_estados.groupby("customer_state")["price"]
    .sum()
    .sort_values(ascending= False)
)
print(valor_por_estado.apply(reais))

# Agrupar pedidos e valores por estado

analise_estados =(
    itens_entregue_estados.groupby("customer_state").agg(
        pedidos = ("order_id","nunique"),
        valor_produtos =("price", "sum")
    )
)

# Calcular participações percentuais

analise_estados["perc_pedidos"] = (
    analise_estados["pedidos"]
    / analise_estados["pedidos"].sum() * 100
)
analise_estados["perc_valor"]  = (
    analise_estados["valor_produtos"]
    / analise_estados["valor_produtos"].sum() * 100
)
analise_estados = analise_estados.sort_values(
    "valor_produtos", ascending= False
)
print(analise_estados)

analise_estados["ticket_medio"] = (
    analise_estados["valor_produtos"] / 
    analise_estados["pedidos"]
)
ranking_ticket = analise_estados.sort_values(
    "ticket_medio", ascending= False
)
print(ranking_ticket[["pedidos", "ticket_medio"]].round(2))

ticket_medio_nacional = (
    itens_entregue_estados["price"].sum()
    / itens_entregue_estados["order_id"].nunique() 
)
print(f"ticket médio nacional: R${ticket_medio_nacional:.2F}")
# Selecionar os estados para comparação
comparativo = analise_estados.loc[
    ["SP","RJ","PB"],
    ["pedidos","ticket_medio"]
].copy()

# Calcular diferença percentual em relação ao Brasil
comparativo["diferenca_pct"] = (
    (comparativo["ticket_medio"]  / ticket_medio_nacional) - 1
) * 100

print(comparativo.round(2))

# Somar os itens de cada pedido da Paraíba
pedidos_pb = (itens_entregue_estados[
    itens_entregue_estados["customer_state"]== "PB"
].groupby("order_id")["price"]).sum()

# Calcular média e mediana dos pedidos
print("Quantidade de pedidos:", len(pedidos_pb))
print("Média: R$", round(pedidos_pb.mean(), 2))
print("Mediana: R$", round(pedidos_pb.median(),2))

# Analisar a distribuição dos valores por pedido
print("Distribuição dos pedidos da Paraíba:")
print(
    pedidos_pb.describe(
        percentiles= [0.25, 0.50,0.75,0.90,0.95,0.99]
    ).round(2)
)
# Calcular o intervalo interquartil
q1 = pedidos_pb.quantile(0.25)
q3 = pedidos_pb.quantile(0.75)
iqr = q3 - q1
# calcular limite superior
limite_superior = q3 + 1.5 * iqr

# indetificar possíveis outliers
pedidos_outliers = pedidos_pb[
    pedidos_pb > limite_superior
]
print("limite superior", round(limite_superior,2))
print("Pedidos acima do limite", len(pedidos_outliers))


# Somar os valores dos pedidos acima do limite
valor_outliers = pedidos_outliers.sum()
# Somar todos os pedidos da Paraíba 
valor_total_pb = pedidos_pb.sum()
#Calcular participação percentual
participacao_outliers =(
    valor_outliers / valor_total_pb
) * 100

print(f"Valor dos possíveis outliers: R$ {reais(valor_outliers)}")
print(f"Valor total da Paraíba: R${reais(valor_total_pb)}")
print(f"Participação dos outliers: {participacao_outliers:.2f}%")

# Selecionar pedidos dentro do limite IQR
pedidos_sem_outliers = pedidos_pb[
    pedidos_pb <=limite_superior
]
# Calcular ticket médio sem outliers
media_sem_outliers = pedidos_sem_outliers.mean()

print("Pedidos considerados:", len(pedidos_sem_outliers))

print(f"Ticket médio original: R$ {pedidos_pb.mean():.2f}")

print(f"Ticket médio sem outliers: R$ {media_sem_outliers:.2f}")

# Verificar duplicidades na chave composta 
duplicados = base_itens.duplicated(
    subset=["order_id", "order_item_id"]
).sum()
print("Chaves compostas duplicadas:", duplicados)