<a id="desafio-pratico"></a>
## 🚀 Desafio Prático
> [**Voltar ao Resumo ⬅️**](../README.md)

Nesta sprint, aprofundei meus conhecimentos em computação em nuvem utilizando AWS, explorei os serviços da `AWS Glue`, `AWS Data Catalog`, `AWS Crawlers`, `AWS Athena` e `AWS IAM` fora isso continuei aplicando os conceitos adquiridos nas sprints anteriores.

---

## 📚 Índice

- [🚀 Desafio](#desafio-pratico)
- [📁 Entregáveis](#entregaveis-do-desafio)
- [⚙️ Tecnologias Utilizadas](#tecnologias-utilizadas)
- [🧩 Etapas do Desafio](#etapas-do-desafio)
  - [📌 Etapa 1 — Criar Jobs no AWS Glue](#etapa-1-criar-jobs)
  - [📌 Etapa 2 — Criando Databese no AWS Data Catalog](#etapa-3-criar-data-catalog)
  - [📌 Etapa 3 - Criando no AWS Crawlers](#etapa-3-criar-crawlers)
  - [📌 Etapa 4 - Verificar tabelas via AWS Athena](#etapa-4-athena)
- [👨‍💻 Codigo Jobs](#codigos-jobs)
- [✅ Conclusão](#conclusao)




---
<a id="entregaveis"></a>
## 📁 Entregáveis do Desafio 

| Arquivo/Item                                                         |
|----------------------------------------------------------------------|
| `docs/` (código, comentários e demais artefatos desenvolvidos)       |
| `.md` (evidências e documentação)                                    |
| `imgs/` (imagens das execuções e resultados)                         |
| `codigo desenvolvido para os jobs, 2 .py`                        |

| Arquivos extras que eu criei                     |
|--------------------------------------------------|
| `cod_python/` (arquivos auxiliares do desafio)   |

---




<a id="tecnologias-utilizadas"></a>
## ⚙️ Tecnologias Utilizadas

- Python
- Spark
- AWS IAM
- AWS Glue
- AWS Data Catalog
- AWS Athena
- AWS CloudWatch

---




### 📂 Organização local dos arquivos:

```
ComapassUol/
├── Sprint_6/
| 
│          
├── desafio/
        └── cod_python/
        |       └── testes/
        |       └── cod_csv.py
        |       └── cod_json.py
        └── data/
               └── parquet_s3/
               └── trusted/
               └── S3_dados_filmes_tmdb.json
```

🛑Observações:

**testes/**
-   Armazena os cod de testes iniciais para posteriormente rodar no AWS Glue

**data**
-   Armazena os resultados dos testes locais

---



### 📂 Estrutura do bucket na AWS S3:

```
Bucket/
├── Layers/
├── Prossed/
├── Raw/
├── Trusted/
```

🛑Observações:


- `Raw/` ➡ pasta que armazena os CSV que esportei inicialmente(Filmes e Series)
- `Layers/` ➡ pasta que armazena a `layer que criei` para AWS Lambda
- `Processed/` ➡ pasta que armazena o `CSV que gerei` com os filmes selecionados 
-  `Trusted/` ➡ pasta que armazena os parquet gerados, apartir do CSV e JSON.

---




<a id="etapas-do-desafio"></a>
## 🔍 Etapas do Desafio

### Execução Desafo:

`Peocessamento Camada Trusted` A cama Truted de um adata lake corresponde a que os estão limpos e são confiaveis. Resultado das diversas fontes de origem, que estão na camada anterior que chamamos de Raw.

Vamos usar o `Apache Spak + AWS Glue`, para integrar os dados da Raw Zone para Trusted Zone.

`OBJ` gerar uma visão padronizada dos dados percistidos no S3, disponicel num database do AWS Glue Catalog e acessivel via AWS Athena.

Todos percistidos na Trusted no formato `PARQUET`, particionado da seguinte forma no momento da ingestão odo dado.

`PATH:` origem_dado, formato, especificação_dado, ano, mes, dia, arquivo

> `Com exeção` dos dados do CSV, que não precisam ser particionados


Todos os jobs Spark serão criados via AWS Glue, separados em 2 jobs:
-   1. responsavel pelo CSV 
-   2. responsavel pelo JSON obtido da API TMDB 

   


<a id="etapa-1-criar-jobs"></a>

### 📌 Etapa 1 — Criar Jobs no AWS Glue

🛑 Observação:
- O meu está em inglês, verifique o idioma padrão da sua conta AWS.

Para criar os jobs, acesse a AWS, procure por: `AWS Glue`, e acesse o primeiro resultado.  
<br><br>

Após isso, acesse na aba lateral: 
- `Visual ETL`

Em seguida, clique em:
- `Script Editor` 
    
Vai abrir uma telinha, em Engine selecione:
- `Spark`

Options:
- `Start fresh`  

Em seguida:
- `Create Script`

Feito isso, seu script está criado. Mas ainda `não está salvo` e `não está configurado`.

### Imagens de cada etapa

![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/criar_job/pesquisa_glue.png)
---
<br>

![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/criar_job/aba_lateral_visual-etl.png)
---
<br>

![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/criar_job/tela_criar_script.png)
---
<br>

![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/criar_job/script_criado.png)
---
<br>

---

<br>    

### Configurar Script do Job

Agora temos que configurar o job para gastar o mínimo possível.

A configuração para os 2 jobs (CSV e JSON) será a mesma.

Com a tela do script aberta, procure por:
- `Job details`
<br><br>

![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/cfg_job/entrar_job-detalis.png)
<br><br>

Após isso, abrirá a tela para as configurações. Em **Basic properties**, configure:

**Nome do script**:
- `Nome`

**IAM Role**:
- `Crie uma com as permissões necessárias ou use uma já criada.` 

**Type**:
- `Spark`

**Glue Version**:
- `Glue 3.0 - Supports Spark 3.1, Scala 3, Python 3`

**Language**:
- `Python`

**Worker type**:
- `G1x`

**Requested number of workers**:
- `2`

**Job bookmark**:
- `Disable`  

**Number of retries**:
- `0`

**Job timeout (minutes)**:
- `60`

> (Demais opções permanecem iguais) 

![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/cfg_job/basic-cfg_01.png)
![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/cfg_job/basic-cfg_02.png)
![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/cfg_job/basic-cfg_03.png)

<br><br><br>

Agora, em **Advanced properties**:

**Script filename**:  
- nome do seu script.

**Spark UI**:  
- Desmarque a opção.

> (Demais opções permanecem iguais)

![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/cfg_job/advanced-cfg_01.png)
![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/cfg_job/advanced-cfg_02.png)

Agora clique em **Save**.

![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/cfg_job/save.png)

<br><br><br>

Pronto! Seu job está criado, com as configurações setadas e salvo. Por fim, basta colar o script na primeira parte, em: `Script`

![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/cfg_job/criar_script.png)

<br><br><br>

Agora clique em **Save**.
<br><br>

Agora sim, seu job está completo, basta rodar clicando em: `RUN`  
![img-pesquisa-glue](../Evidencias/desafio/1_glue_job/cfg_job/save.png)

<br><br><br><br>




<a id="etapa-2-criar-data-catalog"></a>

### 📌 Etapa 2 — Criando database no Data Catalog

Dentro da aba do **AWS Glue**, procure por:
- `Data Catalog` → `Databases`

![img-pesquisa-glue](../Evidencias/desafio/2_data_catalog/criar_database/aba_lateral.png)

Agora, dentro de **Databases**, clique em:
- `Add database`

Isso abrirá uma tela para as configurações do database. Nela, defina:

#### Database details:
- **Name** (obrigatório)
- **Description** *(opcional)*

Feito isso, clique em:
- `Create database`

Pronto! Seu **database** está criado e pronto para uso.

![img-pesquisa-glue](../Evidencias/desafio/2_data_catalog/cfg-databases/tela_1.png)

<br><br><br><br>





<a id="etapa-3-criar-crawlers"></a>

### 📌 Etapa 3 — Criando as Crawlers

Dentro da aba do **AWS Glue**, procure por:
- `Crawlers`

Depois, clique em:
- `Create crawler`

---

#### 🧾 Setar propriedades da Crawler

Após clicar em `Create crawler`, será exibida a tela **Set crawler properties**.

Preencha os seguintes campos:
- `Name` — Nome da Crawler
- `Description` *(opcional)*
- `Tags` *(opcional)*

Clique em:
- `Next`

![img-pesquisa-glue](../Evidencias/desafio/3_crawlers/cfg_crawler/tela_1.png)

---

#### 📁 Escolher fonte de dados

A próxima tela será **Choose data sources and classifiers**.

Em **Data source configuration**, selecione:
- `Not yet`

Clique em:
- `Add data source`

Na tela que abrirá, selecione o local dos dados:

- **Data source:** `S3`
- **Location of S3 data:** `In this account`
- **S3 path:** insira o caminho do bucket com seus arquivos

> Exemplo usado: `s3://bk-desafio-filmes-series/Trusted/Parquet/CSV/`

Marque a opção:
- `Crawl all sub-folders`

Depois clique em:
- `Add an S3 data source`  
- `Next`

![img-pesquisa-glue](../Evidencias/desafio/3_crawlers/cfg_crawler/tela_2.png)

---

#### 🔐 Configurar permissões (IAM)

Na próxima tela **Configure security settings**, defina:

- **IAM role:** selecione uma já existente ou crie uma nova

Clique em:
- `Next`

![img-pesquisa-glue](../Evidencias/desafio/3_crawlers/cfg_crawler/tela_3.png)

---

#### 📦 Definir destino e agendamento

Agora será exibida a tela **Set output and scheduling**.

Em **Output configuration**:
- **Target database:** selecione o database criado no **AWS Data Catalog**
- **Table name prefix (opcional):** coloque um prefixo para a tabela gerada (recomendado)

Em **Crawler schedule**:
- `On demand`

Clique em:
- `Next`

![img-pesquisa-glue](../Evidencias/desafio/3_crawlers/cfg_crawler/tela_4.png)

---

#### ✅ Revisar e criar

A última tela será **Review and create**.

Revise todas as configurações. Se estiver tudo certo, clique em:
- `Create crawler`

![img-pesquisa-glue](../Evidencias/desafio/3_crawlers/cfg_crawler/tela_5.png)

---

Pronto! Sua Crawler foi criada e está pronta para ser executada.





<a id="etapa-4-athena"></a>

### 📌 Etapa 4 — Verificar tabelas via AWS Athena

Entre no **AWS Glue**, vá até:
- `Data Catalog` → `Tables`

Essa aba mostrará as tabelas disponíveis após a execução das Crawlers.

![img-pesquisa-glue](../Evidencias/desafio/4_athena/verificar_dados/abalateral.png)

<br>

#### ✅ Visualizar dados no Athena

Escolha uma das tabelas e clique em:
- `View data`

Isso abrirá uma tela como a imagem abaixo:

![img-pesquisa-glue](../Evidencias/desafio/4_athena/verificar_dados/tela_view_data.png)

<br>

Clique em:
- `Proceed`

Isso abrirá uma nova aba no **AWS Athena**.

![img-pesquisa-glue](../Evidencias/desafio/4_athena/verificar_dados/tela_athena.png)

<br>

No **Athena**, você pode executar comandos SQL para consultar e explorar os dados da tabela.

Exemplo de tela após a execução de uma consulta:

![img-pesquisa-glue](../Evidencias/desafio/4_athena/run_quety_CSV.png)

---

Agora você consegue verificar os dados do seu Data Lake diretamente com SQL no Athena.

<br><br><br>




<a id="codigos-jobs"></a>
## 👨‍💻 Job AWS Glue + Spark — Tratamento de Dados CSV e Exportação Parquet

Este script em Python utiliza **AWS Glue** com **Apache Spark** para processar arquivos CSV e JSON, aplicar padronizações nos dados e salvar como **Parquet**. Abaixo estão os trechos de código comentados e corrigidos.

  - [📌 Job 1 - CSV](#cod-job-csv)
  - [📌 Job 2 - JSON](#cod-job-json)

<br><br><br>


<a id="cod-job-csv"></a>
### Job 1 - CSV


#### 📥 Imports necessários para funcionamento do AWS Glue + Spark

```python
import re
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim, lower, split, expr, when, array_contains
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, FloatType

# Imports específicos do AWS Glue
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
```

  ---

#### ⚙️ Inicialização do Job e parâmetros
```python 
# Recupera os argumentos passados (nome do job e caminhos de entrada/saída)
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'entrada_csv', 'saida_parquet'])

# Criação dos contextos Spark e Glue
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

# Inicialização do job Glue
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Definição dos caminhos de entrada (CSV) e saída (Parquet)
caminho_csv = args['entrada_csv']
path_saida = args['saida_parquet']
```
  ---

#### 🧱 Definição do Schema do CSV
```python 
# Schema utilizado para estruturar a leitura do CSV
schema = StructType([
    StructField("id", StringType(), True),
    StructField("tituloPincipal", StringType(), True),
    StructField("tituloOriginal", StringType(), True),
    StructField("anoLancamento", IntegerType(), True),
    StructField("tempoMinutos", IntegerType(), True),
    StructField("genero", StringType(), True),
    StructField("notaMedia", FloatType(), True),
    StructField("numeroVotos", IntegerType(), True),
    StructField("generoArtista", StringType(), True),
    StructField("personagem", StringType(), True),
    StructField("nomeArtista", StringType(), True),
    StructField("anoNascimento", IntegerType(), True),
    StructField("anoFalecimento", IntegerType(), True),
    StructField("profissao", StringType(), True),
    StructField("titulosMaisConhecidos", StringType(), True),
])

```
  ---

#### 📖 Leitura do arquivo CSV
```python 
df = spark.read.option("header", True) \  # CSV possui cabeçalho
    .option("sep", ";") \                 # Separador usado no CSV
    .schema(schema) \                     # Aplica schema manual
    .option("nullValue", "\\N") \         # Define valor nulo
    .csv(caminho_csv)                     # Caminho do CSV

```
  ---

#### 🛠️ Funções auxiliares para tratamento de dados
```python 
# Converte nomes de colunas para snake_case
def to_snake_case(name):
    s1 = re.sub(r'(.)([A-Z][a-z]+)', r'\1_\2', name)
    s2 = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s1)
    return s2.replace("__", "_").lower()

def renomear_colunas_para_snake_case(df):
    for old_name in df.columns:
        new_name = to_snake_case(old_name)
        if old_name != new_name:
            df = df.withColumnRenamed(old_name, new_name)
    return df

# Padroniza colunas do tipo string: trim, lower e substitui vazios por null
def padronizar_colunas_string(df):
    for field in df.schema.fields:
        if isinstance(field.dataType, StringType):
            nome = field.name
            df = df.withColumn(nome, when(trim(col(nome)) == "", None)
                               .otherwise(lower(trim(col(nome)))))
    return df

```
  ---

#### 🧹 Transformações nos dados
```python 
# Aplica renomeações e padronizações
df = renomear_colunas_para_snake_case(df)
df = padronizar_colunas_string(df)

# Corrige erro de digitação na coluna "titulo_pincipal"
df = df.withColumnRenamed("titulo_pincipal", "titulo_principal")

# Transforma colunas multivaloradas em arrays
col_mult_valoradas = ["genero", "profissao", "titulos_mais_conhecidos"]
for col_name in col_mult_valoradas:
    array_col = f"{col_name}_array"
    df = df.withColumn(array_col, expr(f"transform(split({col_name}, ','), x -> trim(x))"))

# Cria coluna com o gênero principal
df = df.withColumn("genero_principal",
    when(array_contains(col("genero_array"), "drama"), "drama")
    .when(array_contains(col("genero_array"), "romance"), "romance")
    .otherwise("outro")
)

# Cria coluna com os gêneros secundários (exclui o principal)
df = df.withColumn("generos_secundarios",
                   expr("filter(genero_array, x -> x != genero_principal)"))

# Converte colunas numéricas para os tipos adequados
colunas_int = ["ano_lancamento", "tempo_minutos", "numero_votos", "ano_nascimento", "ano_falecimento"]
for col_int in colunas_int:
    if col_int in df.columns:
        df = df.withColumn(col_int, col(col_int).cast(IntegerType()))

if "nota_media" in df.columns:
    df = df.withColumn("nota_media", col("nota_media").cast(FloatType()))
```

  ---

#### 💾 Salvando os dados em formato Parquet
```python 
# Salva o DataFrame em formato Parquet, consolidando em apenas 1 arquivo
df.coalesce(1).write.mode("overwrite").parquet(path_saida)

# Finaliza o job no AWS Glue
job.commit()
```
  ---
<br><br>
  




<a id="cod-job-json"></a>
### Job 2 - JSON

  ---

#### 📥 Imports e Contextos

```python
import sys
import re
from datetime import datetime
from awsglue.context import GlueContext
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from pyspark.sql.functions import col, lower, trim, to_date, year, month, dayofmonth, split, when, array, lit
```

- **Bibliotecas padrão**: sys, re, datetime para manipulação de argumentos, expressões regulares e datas.
- **Glue + Spark**: Inicializa os contextos do AWS Glue e Spark.
- **Funções Spark SQL**: utilizadas para transformações nos dados.

---

#### 🚀 Inicialização dos Contextos Spark e Glue

```python 
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
```

---

#### 🐍 Função para Converter Nomes de Colunas em Snake Case
```python 
def to_snake_case(name):
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
    s2 = re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1)
    return s2.replace("__", "_").lower()
```
-  Converte nomes de colunas de `camelCase` ou `PascalCase` para `snake_case`.

---

#### 📁 Leitura de Parâmetros e Dados JSON
```python 
args = getResolvedOptions(sys.argv, ['S3_INPUT_PATH', 'S3_OUTPUT_PATH'])

input_path = args['S3_INPUT_PATH']
output_path = args['S3_OUTPUT_PATH']
```
- Recebe os caminhos de entrada e saída como argumentos no Glue Job.


```python
df = spark.read.option("multiline", True).json(input_path)
```
- Lê o JSON armazenado no S3, com suporte a arquivos multi-linha.

---

#### 🛠️ Renomeia Colunas para Snake Case
```python 
for old_name in df.columns:
    df = df.withColumnRenamed(old_name, to_snake_case(old_name))

```
---

#### 🧹 Limpeza e Padronização de Dados
```python 
# Remove registros com campos obrigatórios ausentes
df = df.dropna(subset=["titulo_tmdb", "generos", "data_lancamento"])

# Converte data_lancamento para tipo date
df = df.withColumn("data_lancamento", to_date("data_lancamento", "yyyy-MM-dd"))

# Cria colunas separadas para ano, mês e dia
df = df.withColumn("ano", year("data_lancamento"))
df = df.withColumn("mes", month("data_lancamento"))
df = df.withColumn("dia", dayofmonth("data_lancamento"))
```


```python 
# Padroniza colunas de texto para letras minúsculas e sem espaços extras
colunas_texto = [
    "generos", "idioma_original", "idiomas_falados", "status",
    "titulo_tmdb", "titulo_original", "tagline"
]
for col_name in colunas_texto:
    df = df.withColumn(col_name, lower(trim(col(col_name))))

```

```python 
# Filtra apenas registros com nota válida
df = df.filter((col("nota_media") >= 0) & (col("nota_media") <= 10))

# Remove duplicatas com base nos campos chave
df = df.dropDuplicates(["id_tmdb", "titulo_tmdb"])

```


---
#### 🔄 Conversão de Strings em Arrays
```python 

colunas_array = [
    "generos",
    "idiomas_falados",
    "elenco_principal",
    "paises_producao",
    "palavras_chave"
]

for coluna in colunas_array:
    df = df.withColumn(
        coluna,
        when(
            (col(coluna).isNotNull()) & (trim(col(coluna)) != ""),
            split(col(coluna), ",\\s*")
        ).otherwise(array())
    )

```

- Transforma colunas separadas por vírgula em arrays do Spark.


---

#### 🗂️ Definição de Caminho de Saída com Particionamento por Data
```python 
hoje = datetime.today()
ano = hoje.strftime("%Y")
mes = hoje.strftime("%m")
dia = hoje.strftime("%d")

path_saida = f"{output_path}/{ano}/{mes}/{dia}/"

```
---

💾 Escrita em Formato Parquet
```python 
df.coalesce(1) \
    .write \
    .mode("overwrite") \
    .parquet(path_saida)

```

- Consolidado em um único arquivo `(coalesce(1))` para facilitar leitura posterior.
- Salva os dados no caminho particionado dinamicamente por data.

  ---

#### ✅ Logs Finais
```python 
df.printSchema()
df.show(5)

print(f"\nArquivo gravado em: {path_saida}")
print("Processo finalizado.")
```
  ---

  <br><br><br>


<a id="conclusao"></a>

---

### ✅✅ Conclusão

Este desafio reforçou minhas habilidades práticas no uso dos serviços da AWS, incluindo: **Glue**, **Data Catalog**, **Crawlers**, **Athena** e **IAM**.

#### 📌 Principais aprendizados:

- Como **criar, configurar e executar** Visual ETL Jobs e Crawlers;
- Como **criar databases** no **AWS Data Catalog**;
- Como **acessar tabelas** registradas no **Data Catalog** através do **Athena**.

