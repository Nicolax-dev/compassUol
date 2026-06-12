# 🚀 Desafio - ETL, Análise de Dados e Docker
> [**Voltar ao Resumo ⬅️**](../README.md)

Este projeto tem como objetivo a prática e aplicação dos conhecimentos em **Python para ETL e análise de dados**, juntamente com a utilização de **Docker e Docker Compose** para conteinerização e orquestração da aplicação.

  ---

## 📚 Índice

- [🚀 Desafio](#-desafio---etl-análise-de-dados-e-docker)
- [📁 Entregáveis](#-entregaveis-do-desafio)
- [⚙️ Tecnologias Utilizadas](#️-tecnologias-utilizadas)
- [🧩 Etapas do Projeto](#-etapas-do-projeto)
  - [📌 Etapa 1: ETL](#-etapa-1-limpeza-de-dados-etl)
  - [📌 Etapa 2: Análise de Dados](#-etapa-2-análise-de-dados)
  - [📌 Etapa 3: Dockerização](#-etapa-3-dockerização-e-docker-compose)
- [🧪 Execução do Projeto](#-execução-do-projeto)
- [✅ Conclusão](#-conclusão)

  ---

## 📁 Entregaveis do Desafio

| Arquivo/Item                        
|-----------------------------------------------------|
| `etl.py` (script de limpeza de dados)               | 
| `job.py` (script de análise de dados)               | 
| `Dockerfile` (para `etl.py`)                        | 
| `Dockerfile` (para `job.py`)                        | 
| `docker-compose.yml` (para rodar os containers)     | 
| `cdv_limpo.csv` (resultado do ETL)                  | 
| `respostas.txt` (respostas da Etapa 5)              | 
| `Q4.png` (gráfico da questão 4)                     | 
| `Q5.png` (gráfico da questão 5)                     | 
|-----------------------------------------------------|


| Arquivos a mais que eu criei                            |
|---------------------------------------------------------|
| `img_info_desafio` (pasta, img para criar o desafio)    |
| `analise-csv.ipynb` (arquivo jupyter)                   |
| `teste.ipynb` (arquivo jupyter)                         |
|---------------------------------------------------------|

---

## ⚙️ Tecnologias Utilizadas

* Python
* Pandas
* Matplotlib
* Jupyter (para prototipagem)
* Docker
* Docker Compose

---

**Imagens com informações do desafio disponíveis aqui:** [`clique aqui 👋`](./img_info_desafio/)

---

## 🧩 Etapas do Projeto

> **Observação:** Dividi o desafio em 3 etapas.

### Estrutura Inicial

Primeiramente, organizei minha estrutura de pastas, definindo onde cada arquivo seria armazenado:

```
Desafio/
├ etapa_1/
│  ├ analise-csv.ipynb
│  ├ etl.py
│  └ Dockerfile
├ etapa_2/
│  ├ testes.ipynb
│  ├ job.py
│  └ Dockerfile
├ volume/
│  └ concert_tours_by_women.csv
│  └ (arquivos gerados automaticamente: csv_limpo.csv, gráficos, respostas)
├ requeriments.txt
└ docker-compose.yaml
```

> **Imagem da estrutura:**

> ![estrutura-antes](../Evidencias/desafio/etapa-3/estrutura-antes.png)

---

### 📌 Etapa 1: Limpeza de Dados (ETL)

* **Script:** `etl.py`
* **Função:** Processar o arquivo `concert_tours_by_women.csv`, limpar os dados e gerar o arquivo `cdv_limpo.csv`.
* **Output:** Arquivo limpo salvo em `/volume`.

#### Processo:

- Análise exploratória inicial com Excel e Jupyter Notebook (analise-csv.ipynb)

- Identificação e tratamento de inconsistências, como:

  - Datas em formatos diferentes

  - Valores numéricos com texto

  - Dados nulos

- Geração do CSV limpo

- Arquivo Jupyter com os testes iniciais: [analise-csv.ipynb](./etapa_1/analise-csv.ipynb)

- Execução de teste do `etl.py`:

  ---

  <br>

### Explicação do Código de Limpeza (ETL) – etl.py

- Importamos as bibliotecas pandas para manipulação de dados e re para expressões regulares.
``` python
  import pandas as pd
  import re
```

  ---

  <br>

- Tentamos carregar o arquivo CSV original.
- Se o arquivo não existir, mostramos um erro e encerramos o programa.

``` python
  try:
      df = pd.read_csv("/volume/concert_tours_by_women.csv")
      print('Arquivo carregado com sucesso!')
  except FileNotFoundError:
      print("Erro: Arquivo 'concert_tours_by_women.csv' nao foi encontrado.")
      exit()
```

  ---

  <br>

- Função que limpa as colunas de valores monetários, removendo símbolos e caracteres que atrapalham a conversão para número.
- Garante que as colunas fiquem no formato numérico para análise.

``` python
  def limpar_moeda(coluna):
      return (
          coluna.astype(str)
          .str.replace(r'[^\d.]', '', regex=True)  # Remove tudo exceto dígitos e pontos
          .replace(r'\.+', '.', regex=True)        # Remove múltiplos pontos consecutivos
          .replace('', '0')                        # Substitui strings vazias por zero
          .astype(float)                          # Converte para float
      )

```

  ---

  <br>

- Aplicamos a função de limpeza para as colunas de receita, garantindo dados numéricos válidos.


``` python
  df['Actual gross'] = limpar_moeda(df['Actual gross'])
  df['Adjustedgross (in 2022 dollars)'] = limpar_moeda(df['Adjustedgross (in 2022 dollars)'])
  df['Average gross'] = limpar_moeda(df['Average gross'])
```

  ---

  <br>

- Limpeza da coluna com o título das turnês para evitar caracteres especiais e padronizar o texto.

``` python
  df['Tour title'] = (
      df['Tour title']
      .str.replace(r'[†‡*]', '', regex=True)          # Remove símbolos especiais
      .str.replace(r'\[[^\]]+\]', '', regex=True)     # Remove conteúdos dentro de colchetes []
      .str.replace(r'&', '', regex=True)               # Remove o caractere &
      .str.replace(r'\.', '', regex=True)              # Remove pontos
      .str.strip()                                     # Remove espaços extras no começo e fim
  )
```

  ---

  <br>

- Função que extrai os anos do texto da coluna Year(s) usando expressões regulares.
- Cria duas novas colunas: Start Year (ano inicial) e End Year (ano final).
- Quando só tem um ano, o início e fim são iguais.
  
  ``` python
    def extrair_anos(texto):
        if pd.isnull(texto):
            return None, None
        anos = re.findall(r'\d{4}', str(texto))
        if len(anos) == 1:
            return int(anos[0]), int(anos[0])
        elif len(anos) >= 2:
            return int(anos[0]), int(anos[-1])
        return None, None

    df[['Start Year', 'End Year']] = df['Year(s)'].apply(lambda x: pd.Series(extrair_anos(x)))
  ```

  ---

  <br>

- Selecionamos apenas as colunas relevantes para a análise final.

``` python
  colunas_desejadas = [
      'Rank',
      'Actual gross',
      'Adjustedgross (in 2022 dollars)',
      'Artist',
      'Tour title',
      'Shows',
      'Average gross',
      'Start Year',
      'End Year'
  ]

  df_limpo = df[colunas_desejadas]
```

  ---

  <br>


- Salvamos o DataFrame limpo em um arquivo CSV dentro do volume compartilhado entre os containers (/volume).
- Tratamos possíveis erros ao salvar o arquivo.

``` python
  saida_csv = '/volume/csv_limpo.csv'

  try:
      df_limpo.to_csv(saida_csv, index=False, encoding='utf-8')
      print(f"Arquivo limpo e formatado com sucesso!, salvo como 'csv_limpo.csv'")
  except Exception as e:
      print(f"ERRO: Ocorreu um erro ao salvar o arquivo: {e}")
```

  ---

  <br>

`Resumo código:`

-  Carrega o CSV original.
- Limpa colunas numéricas, deixando só números e pontos.
- Limpa textos da coluna Tour title, removendo caracteres especiais.
- Extrai anos de uma coluna textual para colunas numéricas.
- Seleciona as colunas que você quer manter.
- Salva um arquivo CSV limpo para ser usado na próxima etapa do pipeline.

---

<br>

<i> IMG - analise do concert_tours_by_women.csv com Exel </i>

  <img src="../Evidencias/desafio/etapa-1/1_analise_csv-sujo_exel.png" width="600px" />

<br>

<i> IMG - analise do concert_tours_by_women.csv com Jupyter </i>

  <img src="../Evidencias/desafio/etapa-1/1.1_analise_csv-sujo_jup.png" width="600px" />

<br>

<i> IMG - Executado o script ETL.PY </i>

  <img src="../Evidencias/desafio/etapa-1/3_rodando_etl.png" width="600px" />

<br>

### **Comparativo Antes e Depois**

`Original:` 

  <img src="../Evidencias/desafio/etapa-1/2_csv-original-compasso.png" width="600px" />

<br>

`Limpo:`

  <img src="../Evidencias/desafio/etapa-1/4_analise_csv-limpo_exel.png" width="600px" />


---

### 📌 Etapa 2: Análise de Dados

* **Script:** `job.py`
* **Função:** Responder às questões propostas com os dados limpos.
* **Output:**

  * `Q4.png`, `Q5.png`
  * `respostas.txt`

Processo:
  - Utilizei o Jupyter para exploração inicial, testes iniciais,  validação das consultas: [testes.ipynb](./etapa_2/testes.ipynb)

  - Geração dos gráficos e análises consolidadas no script job.py

  - Testes montei o meu scrip etl.py e executei ele.

Saídas:
- respostas.txt (respostas das perguntas Q1, Q2 e Q3)

- Q4.png (gráfico de faturamento por ano da artista destaque)

- Q5.png (gráfico das 5 artistas com maior número de shows)
 
  --- 

  <br>

## Sobre o script job.py

Este script analisa dados de turnês musicais femininas a partir de um arquivo CSV, respondendo perguntas específicas sobre artistas, faturamento e shows, além de gerar gráficos visuais para análise.

### funcionalidades:
- Carrega e valida o arquivo CSV.
- Calcula artista mais frequente e faturamento médio (Q1).
- Identifica turnê com maior faturamento em até 1 ano (Q2).
- Lista as 3 turnês com shows unitários mais lucrativos (Q3).
- Gera gráfico de faturamento anual do artista top (Q4).
- Gera gráfico das 5 artistas com mais shows (Q5).
- Exporta respostas para arquivo texto e salva gráficos em PNG.

### `Vou destacar 3 partes importantes e um pouco mais complexas`, pois o scrip é muito grande.

-  **Q3 — Formatação de saída para Top 3 turnês por valor médio por show.** Neste trecho, o foco está em exibir de forma legível e formatada os dados da análise de lucratividade por show.

```python
  tur_str = tur_valor_show[['Tour title']].to_string(index=False, header=False).replace('\n', '\n    |        ')
  res_pass_3_str = res_pass_3[['Artist', 'Show unit']]\
              .apply(lambda x: f"{x['Artist']} - ${x['Show unit']:,.1f}", axis=1)\
              .to_string(index=False, header=False).replace('\n', '\n    |        ')
```

- `to_string(index=False, header=False):` remove o índice e o cabeçalho da saída.
- `replace('\n', '\n | '):` insere indentação e símbolo de tabela para formatação visual.
- `.apply(lambda x: ...):` formata o valor de "Show unit" com separadores de milhar e 1 casa decimal.

`Objetivo:` tornar o resultado mais apresentável para exportação ou exibição.

  --- 

  <br>

- **Q4 — Distribuição proporcional do faturamento por ano.** Essa parte trata da distribuição do faturamento total de uma turnê ao longo dos anos em que ela ocorreu, assumindo um valor uniforme por ano.

```python 
def calcular_turne(row):
    anos = list(range(int(row["Start Year"]), int(row["End Year"]) + 1))
    fat_por_ano = row["Actual gross"] / len(anos)
    return pd.DataFrame({
        "Ano": anos,
        "Faturamento": [fat_por_ano] * len(anos) 
    })

df_calculado = pd.concat([calcular_turne(row) for _, row in df_taylor.iterrows()])
faturamento_por_ano = df_calculado.groupby("Ano")["Faturamento"].sum()

```
- `range(...):` gera os anos da turnê.
- `fat_por_ano:` divide igualmente o faturamento total entre os anos.
- `concat(...):` junta todos os pequenos DataFrames em um só.
- `groupby("Ano")["Faturamento"].sum():` soma o faturamento total por ano.

`Objetivo:` gerar um gráfico de linha mostrando o faturamento ao longo dos anos para turnês da artista Taylor Swift.
  
  --- 

  <br>

- **Exportação para arquivo .txt + chamadas das funções Q4 e Q5 com tratamento de erro.** Este trecho exporta os resultados das perguntas para um arquivo .txt e garante que as funções Q4 e Q5 sejam chamadas com segurança.

``` python 
# Exporta para um arquivo txt
try:
    with open('/volume/respostas.txt', 'w', encoding='utf-8') as file:
        file.write(res_q1)
        print("Q1 esportado com sucesso")

        file.write(res_q2)
        print("Q2 esportado com sucesso")

        file.write(res_q3)
        print("Q3 esportado com sucesso")

except Exception as e:
    print(f"ERRO: Ocorreu um erro ao salvar o arquivo: {e}")

# Inicia a Q4
try:
    print('Q4 chamada e iniciada com sucesso!!')
    def_q4(df)
except Exception as e:
    print(f"\nERRO: Def_Q4 não foi executada !! Detalhes: {e}")

# Inicia a Q5
try:
    print('Q5 chamada e iniciada com sucesso!!')
    def_q5(df)
except Exception as e:
    print(f"\nERRO: Def_Q5 não foi executada !! Detalhes: {e}")

```

- Usa `try/except` para capturar falhas no processo de exportação ou execução.
- Exibe mensagens personalizadas com o status da operação.
- Permite continuar o código mesmo que alguma etapa falhe.

**IMG - Execução do script**

  ---

<img src="../Evidencias/desafio/etapa-2/1_job.py_rodou-ok.png" width="600px" />

<br>

**IMG - Resultados obtidos**

---

<br>

<i>Respostas -  Q1, Q2 e Q3</i>

  <img src="../Evidencias/desafio/etapa-2/resposta.txt.png" width="600px" />

<br>

<i>IMG - Gráfico Q4 – Faturamento por ano da artista destaque</i>

  <img src="../Evidencias/desafio/etapa-2/grafico-Q4.png" width="600px" />
    
<br>

<i>Gráfico Q5 – As 5 artistas com maior número de shows na base</i>

  <img src="../Evidencias/desafio/etapa-2/grafico-Q5.png" width="600px" />

---

### 📌 Etapa 3: Dockerização e Docker Compose

* **Dockerfile (etl.py):** Cria imagem para execução do ETL.
* **Dockerfile (job.py):** Cria imagem para execução da análise.
* **docker-compose.yml:** Orquestra execução automatizada.
* **Volume:** `./volume` para compartilhar dados entre containers.

<br>

`Objetivo:` Garantir reprodutibilidade dos scripts com conteinerização.

<br>

#### Dockerfile Etapa 1:

```Dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY etl.py .
RUN pip install pandas
CMD ["python", "etl.py"]
```

#### Dockerfile Etapa 2:

```Dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY job.py .
COPY requeriments.txt .
RUN pip install pandas matplotlib
CMD ["python", "job.py"]
```

#### docker-compose.yml:

```yaml
version: '3.8'
services:
  etapa_1:
    build:
      context: ./etapa_1
    image: n1colaxx/img-etl:1.0
    volumes:
      - ./volume:/volume
    working_dir: /app
    command: python etl.py

  etapa_2:
    build:
      context: ./etapa_2
    image: n1colaxx/img-job:1.0
    volumes:
      - ./volume:/volume
    working_dir: /app
    command: python job.py
    depends_on:
      - etapa_1
```

Criei também um `requeriments.txt` para garantir instalação das dependências na Etapa 2.

---

## 🧪 Execução do Projeto

1. Posicione os arquivos corretamente no projeto.
2. Executei:

```bash
docker-compose up --build
```

### 🎯 Verificação de execução:

- Arquivo limpo gerado em volume/csv_limpo.csv

- Arquivo respostas.txt e gráficos gerados e salvos automaticamente no volume

- Logs de execução exibem sucesso em cada etapa

<br>

#### Execução e verificação:

* <h3> executando o comando </h3>
<img src="../Evidencias/desafio/etapa-3/1_run_build.png" width="600px" />

* <h3> imagens de carregamento </h3>
<img src="../Evidencias/desafio/etapa-3/2.1.png" width="600px" />

<img src="../Evidencias/desafio/etapa-3/2.2.png" width="600px" />

<img src="../Evidencias/desafio/etapa-3/2.3.png" width="600px" />

<img src="../Evidencias/desafio/etapa-3/2.4.png" width="600px" />

<img src="../Evidencias/desafio/etapa-3/2.5.png" width="600px" />

* <h3>logs dos scrips </h3>
<img src="../Evidencias/desafio/etapa-3/3_verificando-execucao.png" width="600px" />



#### Estrutura final do projeto após execução dos containers

![estrutura-depois](../Evidencias/desafio/etapa-3/estrutura-depois.png)


### ✅ Conclusão

Todo o fluxo de ETL e análise de dados foi executado com sucesso usando Docker e Docker Compose. Os dados foram limpos corretamente, os gráficos e o arquivo respostas.txt foram gerados como esperado, e as dependências foram corretamente gerenciadas via imagens separadas para cada etapa.
O projeto está funcional, reproduzível e pronto para ser escalado ou adaptado a novos datasets.

`projeto é:`

- Funcional: executa corretamente de ponta a ponta

- Reproduzível: basta rodar um comando para repetir o processo

- Escalável: estrutura modular permite adaptação para novos datasets

