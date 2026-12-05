# Como executar o projeto Olist

## 1. Requisitos

Para reproduzir o projeto, é necessário ter instalado:

- Python
- PostgreSQL
- Power BI Desktop
- Biblioteca Pandas

## 2. Obter os dados

Baixe o conjunto de dados [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).

Extraia os arquivos CSV para a pasta `data/raw/`.

Atenção: o script `exploracao_vendedores.py` utiliza o nome `olist_sellers_dataset (2).csv`. Caso o arquivo baixado tenha outro nome, ajuste o caminho no script.

## 3. Instalar as dependências

Abra o terminal na pasta principal do projeto e execute:

```powershell
python -m pip install -r requirements.txt
```

## 4. Preparar os dados

Crie as pastas `data/raw/` e `data/processed/`, se ainda não existirem.

Execute os scripts Python a partir da pasta principal do projeto.

Prepare primeiro as quatro dimensões:

```powershell
python python/exploracao_cliente.py
python python/exploracao_produto.py
python python/exploracao_vendedores.py
python python/exploracao_data.py
```

Depois, construa a tabela fato:

```powershell
python python/construcao_fato_vendas.py
```

O script de construção da tabela fato utiliza os CSVs das quatro dimensões, por isso deve ser executado após a preparação delas.

Os scripts `exploracao_pedidos.py` e `exploracao_itens.py` também estão disponíveis para consulta e exploração dos dados.

## 5. PostgreSQL

Crie um banco de dados no PostgreSQL.

Consulte o arquivo `sql/README.md` para verificar os scripts de criação das tabelas, a importação dos arquivos CSV e as consultas disponíveis.

Os scripts SQL estão organizados na pasta `sql/`.

## 6. Power BI

Abra:

`powerbi/Olist_BI_Dashboard.pbix`

Configure a conexão PostgreSQL para o servidor e banco de dados utilizados em seu ambiente.

Atualize os dados no Power BI Desktop.

## 7. Validação dos resultados

Após preparar os dados, confira os indicadores gerais:

| Indicador | Resultado esperado |
|---|---:|
| Valor dos produtos | R$ 13.221.498,11 |
| Pedidos entregues | 96.478 |
| Itens | 110.197 |
| Ticket médio | R$ 137,04 |
| Valor do frete | R$ 2.198.275,64 |

Os indicadores consideram exclusivamente itens de pedidos entregues e utilizam a data original da compra.

O valor dos produtos exclui o frete.

## 8. Observação

As pastas de dados originais e processados não são publicadas no repositório. Para reproduzir o projeto, é necessário obter os dados originais na fonte indicada e executar o processo de preparação.