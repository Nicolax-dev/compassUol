import pandas as pd
df_1 = pd.read_parquet("D://Progamas//CompassUol//Sprint_7//Desafio//data//trusted//part-csv.parquet")
print(df_1.head())
print(df_1.dtypes)

df_2 = pd.read_parquet("D://Progamas//CompassUol//Sprint_7//Desafio//data//trusted//part-json.parquet")
print(df_2.head())
print(df_2.dtypes)