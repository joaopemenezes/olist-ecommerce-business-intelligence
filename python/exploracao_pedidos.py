import pandas as pd 
base_pedidos = pd.read_csv("data/raw/olist_orders_dataset.csv")
print(base_pedidos.head())
print(base_pedidos.shape)

# Verificar valores ausentes em cada coluna
print(base_pedidos.isnull().sum())
# Contar pedidos por situação
print(base_pedidos["order_status"].value_counts())
# Filtrar pedidos sem data de entrega
pedidos_sem_entrega = base_pedidos[base_pedidos["order_delivered_customer_date"].isnull()]
print(pedidos_sem_entrega["order_status"].value_counts())

# Identificar pedidos entregues sem data de entrega
pedidos_inconsistentes = base_pedidos[
    (base_pedidos["order_status"] =="delivered") &
    (base_pedidos["order_delivered_customer_date"].isnull())
]
print(pedidos_inconsistentes[
    [
        "order_id",
        "order_status",
        "order_delivered_carrier_date",
        "order_delivered_customer_date"
    ]
].to_string(index = False))
# Verificar pedidos com identificadores duplicados
print(base_pedidos["order_id"].duplicated().sum())

# Verificando cada pedido, pois deve possuir um customer_id correspondente na tabela de clientes.
# Carregar a tabela de clientes
base_clientes = pd.read_csv(
    "data/raw/olist_customers_dataset.csv"
)

pedidos_sem_cliente = ~base_pedidos["customer_id"].isin(
    base_clientes["customer_id"]
)
print(pedidos_sem_cliente.sum())

# Verificar clientes com identificadores duplicados

print(base_pedidos["customer_id"].duplicated().sum())

# Integrar pedidos com informações dos clientes
pedidos_clientes = base_pedidos.merge(
    base_clientes,
    on = "customer_id",
    how =  "left"            
                 )   

print(pedidos_clientes.shape)
print(pedidos_clientes[["customer_city","customer_state"]].isnull().sum())

#Quantidade de pedidos por estado
pedidos_por_estado = (pedidos_clientes["customer_state"].value_counts())
print(pedidos_por_estado)

percentual_estado = (pedidos_por_estado / pedidos_por_estado.sum() * 100 )
print(percentual_estado.round(2))
estados_sudeste = ["SP", "RJ", "MG","ES"]
pedidos_sudeste = pedidos_clientes[
    pedidos_clientes["customer_state"].isin(estados_sudeste)
]
# Calcular a participação do sudeste
percentual_sudeste = (
    len(pedidos_sudeste) / len(pedidos_clientes)
) * 100

print("Pedidos do Sudeste:", len(pedidos_sudeste))
print("Participaçao Sudeste", round(percentual_sudeste, 2),"%")