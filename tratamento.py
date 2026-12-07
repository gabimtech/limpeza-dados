import pandas as pd

df = pd.read_csv("dirty_cafe_sales.csv")

colunas_texto = ["Transaction ID", "Item", "Payment Method", "Location"]
for col in colunas_texto:
    if col in df.columns:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace({"ERROR": pd.NA, "UNKNOWN": pd.NA, "": pd.NA, "nan": pd.NA})

colunas_num = ["Quantity", "Price Per Unit", "Total Spent"]
for col in colunas_num:
    if col in df.columns:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace({"ERROR": pd.NA, "UNKNOWN": pd.NA, "": pd.NA})
        df[col] = pd.to_numeric(df[col], errors="coerce")

sem_total = df["Total Spent"].isna() & df["Quantity"].notna() & df["Price Per Unit"].notna()
df.loc[sem_total, "Total Spent"] = df.loc[sem_total, "Quantity"] * df.loc[sem_total, "Price Per Unit"]

sem_preco = df["Price Per Unit"].isna() & df["Total Spent"].notna() & df["Quantity"].notna() & (df["Quantity"] != 0)
df.loc[sem_preco, "Price Per Unit"] = df.loc[sem_preco, "Total Spent"] / df.loc[sem_preco, "Quantity"]

sem_qtd = df["Quantity"].isna() & df["Total Spent"].notna() & df["Price Per Unit"].notna() & (df["Price Per Unit"] != 0)
df.loc[sem_qtd, "Quantity"] = df.loc[sem_qtd, "Total Spent"] / df.loc[sem_qtd, "Price Per Unit"]

if "Transaction Date" in df.columns:
    df["Transaction Date"] = df["Transaction Date"].astype("string").str.strip()
    df["Transaction Date"] = df["Transaction Date"].replace({"ERROR": pd.NA, "UNKNOWN": pd.NA, "": pd.NA})
    df["Transaction Date"] = pd.to_datetime(df["Transaction Date"], errors="coerce")

df = df.drop_duplicates()
df.to_csv("cafe_sales_limpo.csv", index=False)

for col in ["Item", "Payment Method", "Location"]:
    if col in df.columns:
        df[col] = df[col].fillna("Não informado")

df = df.drop_duplicates()
df.to_csv("cafe_sales_limpo.csv", index=False)

print("Atualizado com sucesso!")
print("\nNulos restantes por coluna:")
print(df.isna().sum())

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