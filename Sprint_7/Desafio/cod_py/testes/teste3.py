#testes aleatoris 

import os
from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.functions import col, trim, lower, levenshtein 

os.environ["HADOOP_HOME"] = r"C:\Hadoop"

spark = SparkSession.builder \
    .appName("ETL_Refined") \
    .getOrCreate()

# lendo os parquet original Trusted Zone
df_csv_original = spark.read.parquet("D://Progamas//CompassUol//Sprint_7//Desafio//data//trusted//part-csv.parquet")
df_json_original = spark.read.parquet("D://Progamas//CompassUol//Sprint_7//Desafio//data//trusted//part-json.parquet")

print("\n Schema assim que leu os Parquet")
df_csv_original.printSchema()
df_json_original.printSchema()

#-----
# normalizando colunas que faltou
#----
df_csv_original = df_csv_original.withColumn(
    "titulo_original", lower(trim(col("titulo_original")))
)
df_json_original = df_json_original.withColumn(
    "titulo_csv", lower(trim(col("titulo_csv")))
)




# ------------------------
# Funções auxiliares
# ------------------------

def adicionar_campo_por_join(
    df_base: DataFrame,          # DataFrame que vai receber o novo campo
    df_lookup: DataFrame,        # DataFrame que tem o campo a ser adicionado
    campo_chave_base: str,       # Nome da chave no df_base para o join
    campo_chave_lookup: str,     # Nome da chave no df_lookup para o join
    campo_lookup_adicionado: str,# Nome da coluna que será adicionada
    nome_final_campo: str = None # Nome final no DataFrame base (pode renomear)
) -> DataFrame:
    nome_final_campo = nome_final_campo or campo_lookup_adicionado

    df_joined = df_base.join(
        df_lookup.select(campo_chave_lookup, campo_lookup_adicionado),
        df_base[campo_chave_base] == df_lookup[campo_chave_lookup],
        how='left'
    )
    
    # Evita conflito de nomes duplicados (ex: id_filme)
    df_joined = df_joined.drop(df_lookup[campo_chave_lookup])
    
    # Renomeia o campo adicionado
    df_result = df_joined.withColumnRenamed(campo_lookup_adicionado, nome_final_campo)

    # Seleciona colunas da base original + campo adicionado
    colunas_base = df_base.columns
    df_result = df_result.select(*colunas_base, nome_final_campo)

    return df_result



#-----------
# Add o campo ID ao df_json
#----------
df_json_original = adicionar_campo_por_join(
    df_json_original,
    df_csv_original,
    campo_chave_base='titulo_csv', # origem -> tb JSON
    campo_chave_lookup='titulo_original', # origem -> tb CSV
    campo_lookup_adicionado='id',
    nome_final_campo='id_filme'
)


print("\n Schema assim que add o campo ID")
df_csv_original.printSchema()
df_json_original.printSchema()

df_csv_original.select("id", "titulo_original").show(36)
df_json_original.select("id_filme", "titulo_csv").show(29)

# selecionado colunas que vou usar 
df_csv = df_csv_original.select("id","tempo_minutos", "nota_media", 
"numero_votos", "genero_principal", "genero_array",  "personagem",
 "nome_artista", "ano_nascimento", "ano_falecimento")

print("\n Schema e total delinhas apos Selecinar as colunas \n")
df_csv.printSchema()
total_linhas_csv = df_csv.count()
print(f"total de linhas CSV : {total_linhas_csv}")

df_json = df_json_original.select("id_filme",
"diretores", "titulo_csv", "paises_producao", "generos", 
"data_lancamento", "duracao", "nota_media", 
"votos", "ano", "mes", "dia", )

df_json.printSchema()
total_linhas_json = df_json.count()
print(f"total de linhas JSON :  {total_linhas_json}")



# Renomeando as colunas
df_csv = df_csv \
    .withColumnRenamed("id", "id_filme") \
    .withColumnRenamed("tempo_minutos", "duracao") \
    .withColumnRenamed("genero_array", "generos") \

df_json = df_json \
    .withColumnRenamed("titulo_csv", "titulo_filme") \
    .withColumnRenamed("paises_producao", "pais_producao") \
    .withColumnRenamed("votos", "numero_votos") \

print("\n Schema apos renomear as Colunas \n")
df_csv.printSchema()
df_json.printSchema()


# Definindo os tipos
df_csv = df_csv.select(
    col("id_filme"), # string
    col("duracao").cast("int"),
    col("nota_media").cast("double"),
    col("numero_votos").cast("long"),
    col("genero_principal"),
    col("generos"),  # já é array
    col("personagem"),
    col("nome_artista"),
    col("ano_nascimento").cast("int"),
    col("ano_falecimento").cast("int")
)

df_json = df_json.select(
    col("id_filme"), # string
    col("diretores"),
    col("titulo_filme"),
    col("pais_producao"),
    col("generos"),
    col("data_lancamento"),
    col("duracao").cast("int"),
    col("nota_media").cast("double"),
    col("numero_votos").cast("long"),
    col("ano").cast("int"),
    col("mes").cast("int"),
    col("dia").cast("int")
)

print("\n Schema CSV final: \n")
df_csv.printSchema()
print("\n Schema JSON final: \n")
df_json.printSchema()

print("\n tabela DF_CSV")
df_csv.select("id_filme", "generos", "genero_principal").show(5)
print("\n tabela DF_JSON")
df_json.select("id_filme", "generos").show(30)
print(f"\nQuantidade de id do CSV: {df_csv.select('id_filme').count()}")
print(f"\nQuantidade de id do JSON: {df_json.select('id_filme').count()}")


df_sem_match = df_json_original \
    .join(df_csv_original.select("titulo_principal"), 
          df_json_original["titulo_csv"] == df_csv_original["titulo_principal"],
          how="left_anti")

print(f"Total de títulos do JSON que não deram match com o CSV: {df_sem_match.count()}")
df_sem_match.select("titulo_csv").show(20, truncate=False)



df_csv_original.groupBy("titulo_principal") \
    .count() \
    .filter("count > 1") \
    .orderBy("count", ascending=False) \
    .show(truncate=False)

df_json_original.groupBy("titulo_csv") \
    .count() \
    .filter("count > 1") \
    .orderBy("count", ascending=False) \
    .show(truncate=False)
