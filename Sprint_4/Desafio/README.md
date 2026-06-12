<a id="desafio-pratico"></a>
## 🚀 Desafio Prático
>   [**Voltar ao Resumo⬅️**](../README.md)


Nesta sprint, aprofundei meus conhecimentos em computação em nuvem utilizando AWS, explorei a utilização da biblioteca Boto3 para integração com serviços da AWS, e continuei aplicando os conceitos adquiridos nas sprints anteriores.


## 📚 Índice

- [🚀 Desafio](#desafio-pratico)
- [📁 Entregáveis](#entregaveis-do-desafio)
- [⚙️ Tecnologias Utilizadas](#tecnologias-utilizadas)
- [🧩 Etapas do Desafio](#etapas-do-desafio)
  - [📌 Etapa 1 — Upload dos Dados](#etapa-1-upload-dos-dados)
  - [📌 Etapa 2 — Análise dos Dados](#etapa-2-analise-dos-dados)
  - [📌 Etapa 3 — Regras Importantes](#etapa-3-regras-importantes)
- [🧪 Execução do Projeto](#execucao-do-projeto)
- [✅ Conclusão](#conclusao)

  ---


<a id="entregaveis"></a>
## 📁 Entregaveis do Desafio 

| Arquivo/Item                                     |
|--------------------------------------------------|
| `.ipynb` (2 arquivos — um para cada etapa)       |
| `.md` (Análises e descrição completa)            |
| `imgs/` (Imagens das execuções e resultados)     |
| `JSON` ou `CSV` (dados processados e gerados)    |

| Arquivos extras que eu criei                     |
|--------------------------------------------------|
| `img_info_desafio/` (Imagens auxiliares do desafio) |

---
<a id="tecnologias-utilizadas"></a>
## ⚙️ Tecnologias Utilizadas

- Python
- Pandas
- Matplotlib
- Jupyter Notebook (para prototipagem)
- `dotenv`
- `os`
- `boto3`
- `logging`
- `botocore.exceptions`

---
<a id="etapas-do-desafio"></a>
## 🔍 Etapas do Desafio

<a id="etapa-1-upload-dos-dados"></a>
### 📌 Etapa 1 — Upload dos Dados

Definir **três questionamentos ou análises** sobre os dados.

A partir de um **script Python (`1_script.ipynb`)**:

- Realizar o upload do arquivo CSV para um bucket S3 recém-criado.
- Utilizar a biblioteca `boto3`.

### ✔️ Análises Definidas:

1. **Q1:** Qual o valor médio do investimento previsto por tipo de fonte de energia?
2. **Q2:** Quais leilões tiveram preço abaixo do preço teto **e** energia vendida superior a 50 MW?
3. **Q3:** Quantos empreendimentos estão localizados em cada estado (UF) e quais são os estados com maior número de projetos vencedores?

---

### 📂 Organização local dos arquivos:

```
Desafio/
├── data/
│ ├── manual.pdf # Manual explicativo dos dados
│ ├── resultado-leiloes-geracao.csv # Arquivo base de dados
├── img-info-desafio/ # Imagens para auxiliar no desenvolvimento
├── notebooks/
│ ├── 1_script.ipynb # Upload e manipulação inicial
│ └── 2_script.ipynb # Análises e respostas
├── .env # Variáveis de ambiente (credenciais)
```


---

### 🔧 Processos realizados no `1_script.ipynb`:

1. Imports das bibliotecas necessárias.
2. Carregamento das variáveis de ambiente (`dotenv`).
3. Criação do cliente AWS (boto3).
4. Criação do bucket no S3.
5. Função para listar buckets existentes.
6. Função para realizar upload dos arquivos.
7. Função para listar objetos dentro do bucket.
8. Execução de todos os processos.

---

<a id="etapa-2-analise-dos-dados"></a>
### 📌 Etapa 2 — Análise dos Dados

A partir do arquivo CSV armazenado no S3, utilizando um novo **script Python (`2_script.ipynb`)**:

- Carregar o arquivo diretamente do S3.
- Realizar as três análises definidas na etapa 1.

### ✔️ Requisitos obrigatórios na etapa:

Utilizar no mínimo uma vez cada uma das operações abaixo:

1. ✔️ **Filtro com dois ou mais operadores lógicos**
2. ✔️ **Função de agregação**
3. ✔️ **Função condicional**
4. ✔️ **Conversão de tipos**
5. ✔️ **Manipulação de datas**
6. ✔️ **Manipulação de strings**

---

### 🔧 Processos realizados no `2_script.ipynb`:

1. Imports das bibliotecas necessárias.
2. Carregamento das variáveis de ambiente.
3. Conexão com o cliente S3.
4. Carregamento do CSV diretamente do bucket.
5. Criação de funções para executar cada uma das análises (Q1, Q2 e Q3).
6. Execução das análises e geração dos outputs (CSV, PNG, etc.).

---

### 📂 Estrutura do bucket na AWS S3:

```
Bucket/
├── dados-entrada/
│ └── resultado-leiloes-geracao.csv # Dados originais
├── dados-gerados/
│ ├── *.csv # Arquivos gerados nas análises
│ ├── *.png # Imagens dos gráficos gerados
├── notebooks/
│ └── 2_script.ipynb # Script de análise rodando no S3
```


---

<a id="etapa-3-regras-importantes"></a>
### 🚨 Etapa 3 — Regras Importantes

Após carregar os dados no bucket, **NÃO é permitido**:

1. Baixar novamente o arquivo do bucket.
2. Utilizar o arquivo local.
3. ⚠️ As operações devem ser feitas **diretamente no arquivo armazenado no bucket**.

> 💡 **Dica:** Teste previamente utilizando um arquivo local, para evitar custos desnecessários com a AWS.

---
<br><br><br><br>





<a id="execucao-do-projeto"></a>
# 📜 Detalhes sobre os Scripts

Dentro da pasta Desafio/data contem um Manual sobre as tabelas do csv "resultado-leiloes-geracao.csv". Ver Manual, [click aqui ...](./data/manual.pdf)
<br><br>

- [📌 Processos no 1_script.ipynb](#🔧-processos-no-1_scriptipynb)
- [📌 Processos no 2_script.ipynb](#🔧-processos-no-2_scriptipynb)

<br><br>
 

<a id="processos-1"></a>
## 🔧 Processos no 1_script.ipynb
<br>

### ✔️ Imports
Aqui são feitos os imports das bibliotecas necessárias:

``` python 
    from dotenv import load_dotenv 
    import os
    import boto3
    import logging
    from botocore.exceptions import ClientError
```

---
<br><br>



### ✔️ Variáveis de Ambiente 
Dentro de um arquivo .env, armazeno as credenciais para acessar a conta da AWS

``` python 
    try:
        load_dotenv(dotenv_path='../.env', override=True)

        aws_access_key_id = os.getenv('AWS_ACCESS_KEY_ID')
        aws_secret_access_key = os.getenv('AWS_SECRET_ACCESS_KEY')
        aws_session_token = os.getenv('AWS_SESSION_TOKEN')
        aws_region = os.getenv('AWS_DEFAULT_REGION')
            
        print(f"✔ Variaveis de ambiente carregadas, Sucesso!\n ")
    except Exception as e:
        print(f'\n ❌ Erro ao carregar variaveis de ambiente: \n {e}')
```

1. Uso` try/except` para tratamento de erros (estrutura muito reutilizada no projeto).
2. `load_dotenv` permite que o Python acesse o arquivo .env e carregue as variáveis de ambiente.

---
<br><br>




### ✔️ Criando o Cliente S3 local da biblioteca boto3
Aqui, não estamos criando literalmente um cliente no serviço S3 da AWS, mas sim instanciando um cliente local da biblioteca boto3, que nos permite realizar chamadas e interagir com o serviço S3 na conta AWS configurada.

``` python 
try:
    s3 = boto3.client(
        's3',
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
        aws_session_token=aws_session_token,
        region_name=aws_region
    )
    print(f'✔ Sucesso ao criar Cliente s3\n')

except Exception as e:
    print(f'\n ❌ Erro ao criar o Cliente s3: \n {e}')
```

### 🛑 Importante: 
Esse processo **não cria conexão permanente nem cria nenhum recurso na AWS**. Ele apenas configura localmente a interface (`client`) que fará requisições HTTP à API da AWS sempre que você executar algum método, como `list_buckets()`, `upload_file()`, `get_object()`, etc.

---
<br><br>



### ✔️ Criando o Bucket 
Aqui criamos um bucket do zero:

```python 
def create_bucket(s3_client, bucket_name, region=None):
    # Se não passar região, tenta pegar do .env
    if region is None:
        region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')

    # Forçar criação somente em us-east-1
    if region != 'us-east-1':
        print(f'❌ Erro: criação de bucket só é permitida na região us-east-1, você passou: "{region}"')
        return False

    try:
        # Em us-east-1 não envia CreateBucketConfiguration
        s3_client.create_bucket(Bucket=bucket_name)
        print(f'✅ Bucket "{bucket_name}" criado com sucesso na região us-east-1!')
        return True

    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'BucketAlreadyOwnedByYou':
            print(f'⚠️ Bucket "{bucket_name}" já existe e pertence a você.')
            return True
        else:
            logging.error(e)
            print(f'❌ Erro ao criar o bucket: {e}')
            return False
        
bucket_name = 'bk-desafio-sprint-4'
create_bucket(s3, bucket_name)  # region opcional, vai usar us-east-1 do .env ou default
```

✅ Detalhes:

1. `def create_bucket(s3_client, bucket_name, region=None):` 

    Função com parâmetros:
    -   `s3_client `-> conexão com a conta S3.
    -   `bucket_name` -> nome do bucket que será criado.
    -   `region=None`-> por padrão vem como `None` (vazio/nulo/indefinido) e assume a região definida no `.env.`
2. **⚠️ Observação Importante:** 
    -   Na região `us-east-1` não se envia `CreateBucketConfiguration`.
    -   Isso porque essa é a região padrão da AWS. Se enviar, gera erro.
3.  `s3_client.create_bucket(Bucket=bucket_name)` 
    -   Comando que cria o bucket de fato.
4. `except ClientError as e:` 
    -   Tratamento de erro específico para erros do cliente AWS.

---
<br><br>




### ✔️ Listando os Buckets
Função para listar todos os buckets do cliente:

``` python 
def listar_buckets_s3():
    print ("\n Def 'listar_buckets_s3' executada com sucesso\n")
    try:
        resposta = s3.list_buckets()
        print('__Buckets disponíveis no cliente S3__')
        for bucket in resposta['Buckets']:
            print(f' - {bucket["Name"]}')
    except Exception as e:
        print(f' \n❌ Erro ao listar buckets do cliente S3:\n {e} \n')

listar_buckets_s3()
```

✅ Detalhes:

1. `resposta = s3.list_buckets()`
    -   Retorna uma lista com todos os buckets da conta.
3. `for bucket in resposta['Buckets']:`
    -   Laço que percorre e exibe cada bucket encontrado.

--- 
<br><br>




### ✔️ Upload de Arquivos
Função responsável por enviar arquivos locais para o bucket na AWS:

```python 
def upload_files(file_path, bucket_name, object_name):
    try:
        s3.upload_file(file_path, bucket_name, object_name)
        print(f"Arquivo '{object_name}' enviado para o bucket '{bucket_name}' \n")
        print("✔ Upload concluído com sucesso.")
    except Exception as e:
        print(f" ❌ Ocorreu um erro no upload: {e}")


upload_files(
    file_path = '../data/resultado-leiloes-geracao.csv',
    object_name = 'dados-entrada/resultado-leiloes-geracao.csv',
    bucket_name = 'bk-desafio-sprint-4'
)
```

✅ Detalhes:

1.  `def upload_files(file_path, bucket_name, object_name):`

    Função recebe:
    -   `file_path`: caminho local do arquivo.
    -   `bucket_name`: nome do bucket que receberá o arquivo.
    -   `object_name`: nome que o objeto terá dentro do bucket.
    **🗂️ Importante:**
        Se você observar `'notebooks/2_script.ipynb'`, o arquivo aparecerá dentro da "pasta" `notebooks` no S3.

        ➝ As pastas no S3 são apenas prefixos na chave, não pastas reais.
2. `upload_files()`
    -   Aqui definimos os parâmetros e executamos o envio do arquivo.


---
<br><br><br><br>




<a id="processos-2"></a>
## 🔧 Processos no 2_script.ipynb

Cada parte esta separada por cedula dentro do jupyter-notebook


### 🧠 Imports utilizados

```python 
from dotenv import load_dotenv
import os
import boto3
import pandas as pd
import io 
import matplotlib.pyplot as plt
```
<br><br>




### 🔑 Carregando as credenciais

```python 
    try:
        load_dotenv(dotenv_path='../.env', override=True)

        aws_access_key_id = os.getenv('AWS_ACCESS_KEY_ID')
        aws_secret_access_key = os.getenv('AWS_SECRET_ACCESS_KEY')
        aws_session_token = os.getenv('AWS_SESSION_TOKEN')
        aws_region = os.getenv('AWS_DEFAULT_REGION')

        print(f"✔ Variaveis de ambiente carregadas, Sucesso!\n ")
    except Exception as e:
        print(f'\n ❌ Erro ao carregar variaveis de ambiente: \n {e}')
```
<br><br>




### 🔗 Conectando ao cliente S3

```python 
    # conectar o cliente s3
    try:
        s3 = boto3.client('s3')
        print("✔ Sucesso ao conectar o cliente ")
    except Exception as e:
        print(f"\n❌ Erro ao conectar no cliente s3: \n {e}")

    bucket_name = 'bk-desafio-sprint-4'
    file_key = 'dados-entrada/resultado-leiloes-geracao.csv'  # Arquivo no bucket
```
<br><br>




### 📄 Carregando o CSV diretamente do bucket

```python 
    def ler_csv(Bucket=bucket_name, Key=file_key):
        try:
            # Ler o arquivo CSV diretamente do S3
            obj = s3.get_object(Bucket=bucket_name, Key=file_key)

            df = pd.read_csv(
                io.BytesIO(obj['Body'].read()),  # Lê o conteúdo binário
                encoding='latin1',
                sep=";"
            )
        
            print("✔ CSV carregado com sucesso do S3!\n")

            return df

        except Exception as e:
            print(f"❌ Erro ao ler o arquivo '{file_key}' do S3:\n{e}")


    df = ler_csv(Bucket=bucket_name, Key=file_key)
```

### 🛑  Trecho Importante

```python 
    df = pd.read_csv(
        io.BytesIO(obj['Body'].read()),  # Lê o conteúdo binário
        encoding='latin1',
        sep=";"
    )
```

### 🔍 Explicação dos parâmetros:

`obj['Body'].read():`
-   🔸 Lê o conteúdo bruto (binário) do arquivo que foi obtido do S3.
-   🔸 `obj `geralmente vem de uma operação como:

        obj = s3.get_object(Bucket=bucket_name, Key='nome_do_arquivo.csv')

`io.BytesIO`(...):
-   🔸 Cria um buffer em memória que transforma os dados binários em um fluxo de bytes, simulando um arquivo.
-   🔸 Isso permite que o pandas leia como se fosse um arquivo real.

`pd.read_csv`(...):
-   🔸 Lê o CSV a partir do buffer.
-   🔸` encoding='latin1'`: Define a codificação do arquivo.
-   🔸 `sep=";"`: Define que o separador das colunas é ponto e vírgula (`;`), muito comum em arquivos CSV no padrão brasileiro.

---

<br><br>


### Dentro do 2_cript destaquei as consultas: 

-   🔍 Q1. Qual o valor médio do investimento previsto por tipo de fonte de energia?
-   🔍 Q2.Quais leilões tiveram preço abaixo do preço teto e também energia vendida maior que 50 MW?
-   🔍 Q3. Quantos empreendimentos estão localizados em cada estado (UF), e quais são os estados com maior número de projetos vencedores?

<br><br>



### Consulta Q1

#### ✅ Descrição:
Essa consulta tem como objetivo calcular o valor médio do investimento previsto agrupado por cada tipo de fonte de energia

```python 
    def def_Q1(df_q1):
        print("\n", '=='*50)
        print('👍 Q1 executada com sucesso!')

        # Converter VlrInvestimentoPrevisto para numérico
        try:
            df_q1['VlrInvestimentoPrevisto'] = (
                df_q1['VlrInvestimentoPrevisto']
                .astype(str)
                .str.replace('.', '', regex=False) 
                .str.replace(',', '.', regex=False)
            )
            df_q1['VlrInvestimentoPrevisto'] = pd.to_numeric(
                df_q1['VlrInvestimentoPrevisto'], errors='coerce'
            )
        except Exception as e:
            print(f"ERRO ao converter **VlrInvestimentoPrevisto**. \n{e}")

        # Agrupar por tipo de fonte de energia e calcular a média
        try:
            resultado = (
                df_q1.groupby('DscFonteEnergia')['VlrInvestimentoPrevisto']
                .mean()
                .reset_index()
                .rename(columns={'VlrInvestimentoPrevisto': 'InvestimentoMedio'})
                .sort_values(by='InvestimentoMedio', ascending=False)
            )
        except Exception as e:
            print(f"ERRO ao agrupar e calcular média. \n{e}")

        # Formatando os números como moeda brasileira
        resultado['InvestimentoMedio'] = resultado['InvestimentoMedio'].apply(
            lambda x: f"R$ {x:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
        )

        display(
            resultado.style
            .set_caption("      valor médio do investimento previsto por tipo de fonte de energia\n")
            .set_table_styles([
            {'selector': 'caption', 'props': [('color', 'wite'), ('font-size', '18px'), ('text-align', 'center'), ('font-weight', 'bold')]},
            {'selector': 'th', 'props': [('font-weight', 'bold'), ('text-align', 'center'), ('border', '1px solid black')]},
            {'selector': 'td', 'props': [('text-align', 'center'), ('border', '1px solid black')]}
            ])
            .hide(axis='index')
        )
        return resultado
```

#### 🛠️ Etapas da Consulta:

1. Conversão de Dados:
    -   A coluna `VlrInvestimentoPrevisto `originalmente está em formato de texto com separadores no padrão brasileiro (ponto para milhar e vírgula para decimal).
    -   A função faz a limpeza desses caracteres para conversão correta:
    -   Remove os pontos (`.`) que representam milhar.
    -   Substitui a vírgula (`,`) por ponto (`.`) para indicar decimal.
    -   Depois, converte a coluna para tipo numérico (`float`).

2. Agrupamento e Cálculo:
    -   Agrupa os dados pela coluna `DscFonteEnergia`.
    -   Calcula a média dos valores de investimento (`VlrInvestimentoPrevisto`) para cada tipo de fonte.

3. Formatação dos Dados:
    -   A média é formatada no padrão de moeda brasileira (`R$ 0.000,00`).

4. Exibição da Tabela:
    -   A tabela é apresentada de forma estilizada, ordenada de forma decrescente pelo valor médio de investimento.

<br>

### 📜 Significado das Colunas:

| Coluna / Descrição                                  |
| ------------------------------------------------------------------ |
| `DscFonteEnergia`------ Descrição do tipo de fonte de energia      |
| `InvestimentoMedio`---- Valor médio do investimento previsto (R\$) |
|--------------------------------------------------------------------|
    
--- 
<br><br>




### Consulta Q2

#### ✅ Descrição:
Essa consulta busca identificar os leilões onde o preço do leilão ficou abaixo do preço teto, e que tiveram energia vendida superior a 50 MW.

```python
    def def_Q2(df_q2):
        print('=='*50)
        print("\n", '👍 Q2 executada')
        
        # Função para converter colunas numéricas com formato brasileiro
        def convert_numeric(df_q2, column):
            try:
                df_q2[column] = (
                    df_q2[column]
                    .astype(str)
                    .str.replace('.', '', regex=False)
                    .str.replace(',', '.', regex=False)
                )
                df_q2[column] = pd.to_numeric(df_q2[column], errors='coerce')
            except Exception as e:
                print(f"Erro ao converter {column}: {e}")

        # Converter colunas necessárias
        convert_numeric(df_q2, 'VlrPrecoTeto')
        convert_numeric(df_q2, 'VlrPrecoLeilao')
        convert_numeric(df_q2, 'VlrEnergiaVendida')

        # Filtrar conforme as condições
        filtro = (
            (df_q2['VlrPrecoLeilao'] < df_q2['VlrPrecoTeto']) &
            (df_q2['VlrEnergiaVendida'] > 50)
        )
        resultado = df_q2.loc[filtro, ['DscNumeroLeilaoCCEE', 'DscTipoLeilao', 'VlrPrecoTeto', 'VlrPrecoLeilao', 'VlrEnergiaVendida']]

        # Ordenar por energia vendida (opcional)
        resultado = resultado.sort_values(by='VlrEnergiaVendida', ascending=False).reset_index(drop=True)

        display(
            resultado.head(5).style
            .set_caption("       Leilões tiveram preço abaixo do preço e \n tetotambém energia vendida maior que 50 MW \n")
            .set_table_styles([
                {'selector': 'caption', 'props': [('color', 'wite'), ('font-size', '18px'), ('text-align', 'center'), ('font-weight', 'bold')]},
                {'selector': 'th', 'props': [('font-weight', 'bold'), ('text-align', 'center'), ('border', '1px solid black')]},
                {'selector': 'td', 'props': [('text-align', 'center'), ('border', '1px solid black')]}
            ])
            .hide(axis='index')
        )
        return resultado
```

#### 🛠️ Etapas da Consulta:

1. Conversão de Dados:

    As colunas `VlrPrecoTeto`, `VlrPrecoLeilao` e `VlrEnergiaVendida` são convertidas do formato de texto (com separadores no padrão brasileiro) para formato numérico.

    -   Segue o mesmo procedimento da Q1:
    -   Remove pontos (`.`) dos milhares.
    -   Troca vírgulas (`,`) por pontos (`.`) para decimal.

2. Aplicação de Filtros:
    -   Condição 1: O valor do preço do leilão (`VlrPrecoLeilao`) deve ser menor que o preço teto (`VlrPrecoTeto`).
    -   Condição 2: A quantidade de energia vendida (`VlrEnergiaVendida`) deve ser maior que 50 MW.

3. Organização dos Dados:
    -   São selecionadas as seguintes colunas para exibição:
        -   `DscNumeroLeilaoCCEE`, `DscTipoLeilao`, `VlrPrecoTeto`, `VlrPrecoLeilao`, `VlrEnergiaVendida`.
    -   A tabela é ordenada pela coluna `VlrEnergiaVendida` em ordem decrescente.

4. Exibição da Tabela:
    -   São exibidos os 5 principais resultados, de forma estilizada.

<br>

#### 📜 Significado das Colunas:

| Coluna /  Descricao                                     |
|---------------------------------------------------------------------------------------|
| `DscNumeroLeilaoCCEE`----- Número e descrição do leilão na CCEE                       |
| `DscTipoLeilao`----------- Tipo do leilão (Ex.: Energia Nova, Energia Existente, etc) |
| `VlrPrecoTeto`------------ Valor do preço teto definido para o leilão (R$)            |
| `VlrPrecoLeilao`---------- Valor do preço efetivo no leilão (R$)                      |
| `VlrEnergiaVendida`------- Quantidade de energia vendida no leilão (MW)               |
|----------------------------------------------------------------------------------------|


---
<br><br>





### Consulta Q3

#### ✅ Descrição:
Essa consulta realiza uma análise geográfica dos leilões, mostrando:

Quantidade de empreendimentos por estado.

Quantidade de projetos vencedores por estado.

Além disso, também gera dois gráficos ilustrando os resultados.

```python 

# 1. Quantidade de empreendimentos por estado (UF)
def empreendimentos_por_estado(df):
    df_empreendimentos = df['SigUFPrincipal'].value_counts().reset_index()
    df_empreendimentos.columns = ['UF', 'Quantidade']
    df_empreendimentos = df_empreendimentos.sort_values(by='Quantidade', ascending=False)
    return df_empreendimentos

# 2. Estados com maior número de projetos vencedores (por estado do empreendimento vencedor)
def projetos_vencedores_por_estado(df):
    df_vencedores = df.groupby('SigUFPrincipal')['DscEmpresaVencedora'].count().reset_index()
    df_vencedores.columns = ['UF', 'QuantidadeProjetosVencedores']
    df_vencedores = df_vencedores.sort_values(by='QuantidadeProjetosVencedores', ascending=False)
    return df_vencedores

# 3. Gráfico dos empreendimentos / projetos vencedores por estado
def plot_grafico(df_x, nome_grafico, coluna_quantidade, titulo, nota, cor):
    try:  
        plt.figure(figsize=(12,6))
        plt.barh(df_x['UF'], df_x[coluna_quantidade], color=cor)
        plt.xlabel('Quantidade')
        plt.ylabel('Estado (UF)')
        plt.title(titulo, fontsize=14, weight='bold')
        plt.gca().invert_yaxis()
        plt.grid(axis='x')

        #  Adiciona anotação como legenda no rodapé
        plt.annotate(
            nota,
            xy=(0.5, -0.3), 
            xycoords='axes fraction',
            ha='center',
            fontsize=7,
            style='italic'
        )

        plt.tight_layout()

        try:
            grafico_buffer = io.BytesIO()

            plt.savefig(grafico_buffer, format='png', bbox_inches='tight')
            grafico_buffer.seek(0)

            s3.put_object(
                Bucket=bucket_name,
                Key=f'dados-gerados/{nome_grafico}.png',
                Body=grafico_buffer,
                ContentType='image/png'
            )

            print(f"\n✔ Gráfico {nome_grafico}.png exportado para o bucket '{bucket_name}/dados-gerados'.")
            
            plt.show()
            plt.close()
        except Exception as er:
            print(f'Erro ao Exportar grafico {nome_grafico}: \n {er}')

    except Exception as e:
        print(f"❌ Erro ao plotar '{nome_grafico}':\n {e}")


# Função principal que chama as outras
def def_Q3(df_q3):
    print("\n",'=='*50)
    print('👍 Q3 executada')

    # Trata as datas
    df_q3['DatLeilao'] = pd.to_datetime(df_q3['DatLeilao'], errors='coerce')
    df_q3 = df_q3[df_q3['DatLeilao'].dt.year >= 2020].copy()
    df_q3['DatLeilaoFormatada'] = df_q3['DatLeilao'].dt.strftime('%d/%m/%Y')
    df_leiloes_unicos = df_q3[['DscNumeroLeilaoCCEE', 'DatLeilaoFormatada']].drop_duplicates().reset_index(drop=True)

    display(
        df_leiloes_unicos.style
        .set_caption("      Leilões realizados a partir de 2020")
        .set_table_styles([
            {'selector': 'caption', 'props': [('color', 'wite'), ('font-size', '18px'), ('text-align', 'center'), ('font-weight', 'bold')]},
            {'selector': 'th', 'props': [('font-weight', 'bold'), ('text-align', 'center'), ('border', '1px solid black')]},
            {'selector': 'td', 'props': [('text-align', 'center'), ('border', '1px solid black')]}
        ])
        .hide(axis='index')
    )
    print("Significado das colunas:")
    print("- DscNumeroLeilaoCCEE → Descrição do número do leilão na CCEE (Ex.: '33º LEN' = 33º Leilão de Energia Nova)")
    print("- DatLeilaoFormatada → Data em que o leilão foi realizado (formato: dia/mês/ano)")


    df_empreendimentos = empreendimentos_por_estado(df_q3)
    df_vencedores = projetos_vencedores_por_estado(df_q3)
    
    
    plot_grafico(
        df_empreendimentos, 
        "Q3_GRAFICO_1",
        "Quantidade", 
        "Quantidade de Empreendimentos por Estado", 
        "Nota: Como não há informação direta do estado dos vencedores, consideramos a UF do empreendimento em 'SigUFPrincipal'.",
        "orange"
    )

    plot_grafico(
        df_vencedores, 
        "Q3_GRAFICO_2",
        "QuantidadeProjetosVencedores", 
        "Projetos Vencedores por Estado", 
        "Nota: A contagem de projetos vencedores é feita pela quantidade de registros agrupados por estado e empresa vencedora. \n (Sim fica identico ao primeiro grafico)",
        "purple"
    )

    return df_leiloes_unicos.copy()

```

#### 🛠️ Etapas da Consulta:
1. Tratamento das Datas:
    -   Converte a coluna `DatLeilao`para o tipo `datetime`.
    -   Filtra os dados para mostrar apenas leilões realizados a partir de 2020.
    -   Cria uma nova coluna `DatLeilaoFormatada` no formato `dd/mm/yyyy`.

2. Tabela de Leilões Realizados a partir de 2020:
    -   Exibe uma tabela com os leilões e suas respectivas datas.

3. Análise 1 — Empreendimentos por Estado:
    -   Conta a quantidade de empreendimentos agrupados pela coluna `SigUFPrincipal`(sigla da unidade federativa do empreendimento).
    -   Organiza os dados em ordem decrescente de quantidade.

4. Análise 2 — Projetos Vencedores por Estado:
    -   Agrupa os dados pela coluna `SigUFPrincipal` e contabiliza a quantidade de projetos vencedores (`DscEmpresaVencedora`).
    -   Organiza os dados em ordem decrescente de quantidade.

5. Geração de Gráficos:
    -   Gráfico 1: Quantidade de empreendimentos por estado (cor laranja).
    -   Gráfico 2: Quantidade de projetos vencedores por estado (cor roxa).
    -   Ambos os gráficos são do tipo barras horizontais.

6. Exportação dos Gráficos:
    -   Os gráficos são exportados automaticamente para um bucket S3 na pasta `dados-gerados`.


#### 📜 Significado das Colunas:
| Coluna / Descrição                                     |
| ------------------------------------------------------------------------- |
| DscNumeroLeilaoCCEE ------------- Número do leilão na CCEE                      |
| DatLeilaoFormatada -------------- Data do leilão formatada no padrão dd/mm/yyyy |
| UF ------------------------------ Sigla do estado (UF)                          |
| Quantidade ---------------------- Quantidade de empreendimentos no estado       |
| QuantidadeProjetosVencedores ---- Quantidade de projetos vencedores no estado   |
|---------------------------------------------------------------------------------|



### 🛑 Importande

Na Q3, a exportação do gráfico fica dentro da função `plot_grafico`, pois dessa forma o processo fica mais organizado e facilita o envio automático para o bucket.

```Python
    s3.put_object(
        Bucket=bucket_name,
        Key=f'dados-gerados/{nome_grafico}.png',
        Body=grafico_buffer,
        ContentType='image/png'
    )
```

### 🔍 Explicação dos parâmetros:

`Bucket=bucket_name:`
-   🔸 Nome do bucket onde será salvo.

`Key=f'dados-gerados/{nome_grafico}.png':`
-   🔸 Caminho e nome do arquivo dentro do bucket.
-   🔸 A imagem será salva na pasta `dados-gerados` com o nome definido na variável `nome_grafico` (ex.: '`grafico_analise.png`').

`Body=grafico_buffer:`
-   🔸 O conteúdo binário da imagem.
-   🔸 Esse buffer geralmente é gerado assim:

        grafico_buffer = io.BytesIO()
        plt.savefig(grafico_buffer, format='png')
        grafico_buffer.seek(0)
    -   🔸 Isso captura o gráfico gerado pelo matplotlib e mantém na memória.

`ContentType='image/png':`
-   🔸 Informa ao S3 que esse arquivo é uma imagem PNG.
-   🔸 Isso é importante para que o S3 entenda o tipo do arquivo e permita visualização ou download adequado.

---
<br><br>




### ✔️ Função para Exportar Arquivos para o Bucket S3

Essa função `def_exportar` recebe um DataFrame resultante (`res_x`) e um nome de arquivo (`nome_arquivo`) para exportar os dados como CSV diretamente para o bucket S3 na pasta `dados-gerados`.

```python   
    # Def para Exportar
    def def_exportar(res_x, nome_arquivo):
        try:        
            df_resultado= res_x.copy()
            
            # Salvar CSV na memória (buffer)
            csv_buffer = io.StringIO()
            
            # Exportar para CSV
            df_resultado.to_csv(csv_buffer, index=False, encoding='utf-8-sig')

            # Enviar para o bucket na pasta 'dados-gerados'
            s3.put_object(
                Bucket=bucket_name,
                Key=f'dados-gerados/{nome_arquivo}.csv',
                Body=csv_buffer.getvalue()
            )

            print(f'\n✔ {nome_arquivo}.csv exportado com sucesso para o bucket "{bucket_name}/dados-gerados".')
        except Exception as e:
            print(f'Erro ao exportar {nome_arquivo}. \n {e}')
```

### Detalhes importantes:

-   Usa `io.StringIO()` para criar um arquivo CSV em memória, evitando salvar no disco.
-   to_csv com `index=False` para não salvar o índice do DataFrame.
-   Codificação `utf-8-sig` para compatibilidade com Excel.
-   Usa `s3.put_object` para enviar o arquivo CSV direto para o bucket, dentro da pasta `dados-gerados`.
-   Usa `try/except` para capturar e mostrar erros de exportação.

--- 
<br><br>





### ✔️ Execução das Funções e Exportação dos Resultados
Esta célula executa as funções de análise (def_Q1, def_Q2, def_Q3), salva seus resultados em DataFrames e os exporta usando a função `def_exportar.`

``` python
    df_q1 = df.copy()
    res_Q1 = def_Q1(df_q1)
    def_exportar(res_Q1, 'Q1_resultado')

    df_q2 = df.copy()
    res_Q2 = def_Q2(df_q2)
    def_exportar(res_Q2, 'Q2_resultado')

    df_q3 = df.copy()
    res_Q3_leiloes_2020 = def_Q3(df_q3)
    def_exportar(res_Q3_leiloes_2020, 'Q3_resultado')
```

#### O que acontece:

-   Faz cópias do DataFrame original para não alterar os dados originais.
-   Executa as funções de análise para cada consulta (Q1, Q2, Q3).
-   Usa def_exportar para salvar cada resultado como CSV no bucket S3, com nomes claros.
-   Automatiza o processo de análise + exportação para facilitar o fluxo.

--- 
<br><br>1

Resultado das consultas EXIBIDOS NO `JUPTER-NOTEBOOK`:

### Q1
![Q1](/Sprint_4/Evidencias/Desafio/img-res-cunsulta-notbook/Q1.png)
<br>

### Q2
![Q2](/Sprint_4/Evidencias/Desafio/img-res-cunsulta-notbook/Q2.png)
<br>

### Q3 Tabela
![Q3_tabela](/Sprint_4/Evidencias/Desafio/img-res-cunsulta-notbook/Q3_tabela.png)
<br>

### Q3 Grafico 1
![Q3_grafico_1](/Sprint_4/Evidencias/Desafio/img-res-cunsulta-notbook/Q3_grafico1.png)
<br>

### Q3 Grafico 2
![Q3_grafico_2](/Sprint_4/Evidencias/Desafio/img-res-cunsulta-notbook/Q3_grafico2.png)

<br><br>



<a id="conclusao"></a>

---

### ✅ Conclusão

Este desafio foi essencial para consolidar o entendimento sobre integração de pipelines de dados com serviços de nuvem, além de reforçar habilidades práticas no uso da biblioteca Boto3, AWS S3, e manipulação de dados com Pandas.

Os principais aprendizados incluem:

-   Como criar buckets e fazer upload de arquivos para a nuvem.
-   Como consumir dados diretamente do S3, eliminando a dependência de arquivos locais.
-   Aplicação de operações de transformação de dados, como filtros, agregações, manipulação de strings, datas e tipos.
-   Implementação de exportação automática dos resultados (dados e gráficos) diretamente para a nuvem.
-   Este projeto simula uma etapa muito comum no mercado de dados, onde profissionais trabalham diretamente com dados armazenados na nuvem, realizam processamento e entregam resultados também em ambiente cloud.
-   Além disso, foi possível reforçar conceitos importantes como organização de projetos, versionamento de arquivos, boas práticas em Python e segurança na gestão de credenciais utilizando variáveis de ambiente.



