import pandas as pd

df = pd.read_csv("cafe_sales_limpo.csv")

# Faturamento total por produto (do maior para o menor)
faturamento_item = (
    df.groupby("Item")["Total Spent"]
    .sum()
    .sort_values(ascending=False)
)
print("Faturamento total por Item:")
print(faturamento_item)

# Quantidade de transações por forma de pagamento
vendas_pagamento = df["Payment Method"].value_counts()
print("\nTransações por Payment Method:")
print(vendas_pagamento)

# Faturamento total por local (In-store, Takeaway, Não informado...)
faturamento_local = (
    df.groupby("Location")["Total Spent"]
    .sum()
    .sort_values(ascending=False)
)
print("\nFaturamento total por Location:")
print(faturamento_local)