# Instruções
> [**Voltar ⬅️**](../README.md)

> [**Voltar ao Inicio ⬅️**](../../README.md)


Este documento apresenta o passo a passo seguido para realizar o desafio proposto, incluindo:

- Explicações detalhadas das etapas.
- Trechos de código com comentários.
- Relacionamento com a pasta de evidências (imagens).
<br>
<br>



# Etapas
## 1. Normalizar Base de dados ➡ [Etapa 1](etapa_1)
## 2. Modelo Dimencional Baseado no Modelo Relacional ➡ [Etapa 2](etapa_2)
<br>


<h2>Normalização de Banco de Dados - Processo e Implementação

### Introdução

Este documento detalha o processo de normalização aplicado à tabela `tb_locacao`, que contém dados de uma concessionária de veículos. A normalização visa eliminar redundâncias, melhorar a integridade dos dados e otimizar o armazenamento, criando um modelo relacional adequado que posteriormente servirá de base para um modelo dimensional.
<br>
<br>

### Análise inicial

O primeiro passo foi analisar o desafio proposto. A tarefa consistia em:

- Receber uma única tabela (`tb_locacao`) como base.
- Realizar sua **normalização** para um modelo **relacional**.
- Em seguida, construir um modelo **dimensional** a partir dos dados.

Iniciei pela **normalização**, analisando a estrutura da `tb_locacao`, que foi a tabela base fornecida:

![tb_locacao](etapa_1/img_tabelas/tb_locacao.jpg)

A tabela `tb_locacao` apresentava vários problemas típicos de uma estrutura não normalizada:

- **Redundância de dados**: Informações de clientes, carros, vendedores e combustíveis se repetiam em cada registro de locação
- **Dependências transitivas**: Atributos não-chave dependiam de outros atributos não-chave
- **Mistura de conceitos**: Diferentes entidades de negócio (clientes, carros, locações) estavam mescladas em uma única estrutura
- **Dificuldade de manutenção**: Atualizações, inserções e exclusões poderiam gerar inconsistências nos dados

---

### Aplicando as formas normais

Após a análise, apliquei as formas normais até a **3ª Forma Normal (3FN)**.

#### 1ª Forma Normal (1FN)
- **Objetivo**: Garantir que cada coluna contenha apenas valores atômicos (indivisíveis)
- **Aplicação**: A tabela original já apresentava valores atômicos, sem campos multivalorados ou arrays

#### 2ª Forma Normal (2FN)
- **Objetivo**: Remover dependências parciais de chaves compostas
- **Aplicação**: Identifiquei que atributos como `nomeCliente`, `cidadeCliente` dependiam apenas do `idCliente`, assim como `marcaCarro`, `modeloCarro` dependiam apenas do `idCarro`
- **Solução**: Criei tabelas separadas para clientes, carros, vendedores e combustíveis

#### 3ª Forma Normal (3FN)
- **Objetivo**: Eliminar dependências transitivas entre atributos não-chave
- **Aplicação**: Identifiquei que `tipoCombustivel` dependia de `idCombustivel`, não diretamente da chave primária da tabela
- **Solução**: Criei uma tabela separada para combustíveis

---

### Identificação das Entidades e Relacionamentos

Após a análise das dependências funcionais, identifiquei cinco entidades principais:

1. **Clientes**: Informações sobre os clientes da concessionária
2. **Carros**: Dados sobre os veículos disponíveis para locação
3. **Vendedores**: Funcionários que realizam as locações
4. **Combustíveis**: Tipos de combustível utilizados nos veículos
5. **Locações**: O evento principal que relaciona clientes, carros e vendedores

### Modelo Relacional

Com base nas regras acima, foi criado um **DER** para visualizar como ficariam os relacionamentos entre as tabelas normalizadas.

#### DER da tabela normalizada:
![DER Normalizado](etapa_1/img_tabelas/der_tb_normalizada.jpg)

### Explicação dos relacionamentos:
- **Locações → Clientes**: Relação 1:N (um cliente pode ter várias locações)
- **Locações → Carros**: Relação 1:N (um carro pode ser alugado múltiplas vezes)
- **Locações → Vendedores**: Relação 1:N (um vendedor pode realizar múltiplas locações)
- **Carros → Combustíveis**: Relação N:1 (vários carros podem utilizar o mesmo tipo de combustível)

---

### Novas tabelas criadas após normalização

- `carros`
- `clientes`
- `combustiveis`
- `locacoes`
- `vendedores`

Essas tabelas foram criadas a partir da decomposição da tabela original, seguindo os princípios da normalização. Essa separação permite uma estrutura mais organizada, sem redundâncias e com maior integridade dos dados.

---

## Estrutura das Tabelas Normalizadas

### Tabela `clientes`

```sql
CREATE TABLE clientes (
    id_cliente INT PRIMARY KEY,        -- Identificador único do cliente
    nome_cliente VARCHAR(100),         -- Nome completo do cliente
    cidade_cliente VARCHAR(100),       -- Cidade onde o cliente reside
    estado_cliente VARCHAR(50),        -- Estado (UF) do cliente
    pais_cliente VARCHAR(50)           -- País de residência do cliente
);
```

Esta tabela armazena informações completas dos clientes. Cada cliente possui um identificador único e seus dados de localização. A separação desses dados em uma tabela própria elimina a redundância e facilita atualizações de endereço.


<br>

### Tabela `carros`

```sql
CREATE TABLE carros (
    id_carro INT PRIMARY KEY,          -- Identificador único do veículo
    classi_carro VARCHAR(50),          -- Classificação/categoria do veículo (ex: econômico, luxo)
    marca_carro VARCHAR(50),           -- Marca/fabricante do veículo
    modelo_carro VARCHAR(50),          -- Modelo específico do veículo
    ano_carro INT,                     -- Ano de fabricação
    id_combustivel INT,                -- Referência ao tipo de combustível (chave estrangeira)
    FOREIGN KEY (id_combustivel) REFERENCES Combustiveis(id_combustivel)  -- Garante integridade referencial
);
```

Esta tabela contém os dados dos veículos disponíveis para locação. A referência ao combustível é mantida como chave estrangeira, estabelecendo um relacionamento com a tabela `combustiveis`. O uso de FOREIGN KEY garante que nenhum carro possa ter um tipo de combustível inexistente.


<br>

### Tabela `combustiveis`

```sql
CREATE TABLE combustiveis (
    id_combustivel INT PRIMARY KEY,    -- Identificador único do combustível
    tipo_combustivel VARCHAR(50)       -- Descrição do tipo (gasolina, etanol, diesel, etc.)
);
```

Tabela simples que armazena os tipos de combustível. Foi separada pois representa uma entidade própria e elimina a redundância de repetir o nome do combustível em cada registro de carro. Além disso, facilita a adição de novos tipos de combustíveis sem alteração na estrutura das outras tabelas.


<br>

### Tabela `vendedores`

```sql
CREATE TABLE vendedores (
    id_vendedor INT PRIMARY KEY,       -- Identificador único do vendedor
    nome_vendedor VARCHAR(100),        -- Nome completo do vendedor
    sexo_vendedor SMALLINT,            -- Indicador de gênero: 0 para masculino, 1 para feminino
    estado_vendedor VARCHAR(50)        -- Estado onde o vendedor atua
);
```

Armazena os dados dos vendedores da concessionária, facilitando atualizações de informações sem afetar o histórico de locações. O uso de SMALLINT para o sexo economiza espaço de armazenamento e melhora a performance em consultas com filtros por gênero.


<br>

### Tabela `locacoes`

```sql
CREATE TABLE locacoes (
    id_locacao INT PRIMARY KEY,                    -- Identificador único da locação
    id_cliente INT,                                -- Referência ao cliente (chave estrangeira)
    id_carro INT,                                  -- Referência ao carro (chave estrangeira)
    id_vendedor INT,                               -- Referência ao vendedor (chave estrangeira)
    data_locacao DATETIME,                         -- Data em que a locação foi realizada
    hora_locacao TIME,                             -- Hora específica da locação
    data_entrega_locacao DATE,                     -- Data prevista para devolução
    hora_entrega_locacao TIME,                     -- Hora prevista para devolução
    qtd_diaria_locacao INT,                        -- Quantidade de dias da locação
    vlr_diaria_locacao DECIMAL(10, 2),             -- Valor cobrado por dia
    km_carro INT,                                  -- Quilometragem do carro no momento da locação
    FOREIGN KEY (id_cliente) REFERENCES Clientes(id_cliente),      -- Garante integridade referencial
    FOREIGN KEY (id_carro) REFERENCES Carros(id_carro),            -- Impede locações com carros inexistentes
    FOREIGN KEY (id_vendedor) REFERENCES Vendedores(id_vendedor)   -- Associa a locação a um vendedor válido
);
```

Esta é a tabela central que representa o evento de locação. Ela mantém apenas os dados específicos da locação e referências (chaves estrangeiras) para as entidades relacionadas. Esta estrutura elimina a redundância e mantém as regras de integridade referencial.

As chaves estrangeiras estabelecem conexões com as outras tabelas e impõem regras de integridade: por exemplo, não é possível registrar uma locação para um cliente que não existe na tabela de clientes.
<br><br><br>





## Inserção dos dados

Com as tabelas criadas, foi necessário inserir os dados nelas. Os dados foram extraídos da tabela `tb_locacao`, porém com cuidado, pois as colunas e estruturas não eram exatamente iguais.

Para garantir a integridade durante a migração, os dados foram transferidos da tabela original para as novas tabelas normalizadas seguindo uma ordem específica:

1. Primeiro as tabelas sem dependências (clientes, combustíveis, vendedores)
2. Em seguida, tabelas com dependências simples (carros)
3. Por último, a tabela central com múltiplas dependências (locações)

Comando utilizado para inserir dados nas tabelas.

Tabela Clientes:

```sql
-- Inserção de dados na tabela de clientes com eliminação de duplicatas
INSERT INTO clientes (id_cliente, nome_cliente, cidade_cliente, estado_cliente, pais_cliente)
SELECT DISTINCT 
    idCliente,      -- Preserva o ID original do cliente para manter referências
    nomeCliente,    -- Nome do cliente da tabela origem
    cidadeCliente,  -- Cidade do cliente
    estadoCliente,  -- Estado (UF) do cliente
    paisCliente     -- País do cliente
FROM tb_locacao;    -- Origem dos dados
```

A cláusula `DISTINCT` foi crucial para garantir que não houvesse duplicidade de registros nas entidades. Como cada cliente pode aparecer múltiplas vezes na tabela original (uma vez para cada locação realizada), precisamos selecionar apenas registros únicos para a tabela `clientes`.


![img clientes](etapa_1/img_tabelas/exibicao_clientes.jpg)

--- 

Para a tabela `combustiveis`:

```sql
-- Inserção na tabela de combustíveis, mantendo apenas valores únicos
INSERT INTO combustiveis (id_combustivel, tipo_combustivel)
SELECT DISTINCT 
    idCombustivel,     -- Identificador do combustível 
    tipoCombustivel    -- Descrição (Gasolina, Diesel, etc.)
FROM tb_locacao;       -- Fonte dos dados
```
![img combustivel](etapa_1/img_tabelas/exibicao_combustivel.jpg)

--- 

Para a tabela `carros`, que possui uma dependência da tabela `combustiveis`:

```sql
-- Inserção na tabela de carros, preservando a relação com combustíveis
INSERT INTO carros (
    id_carro, 
    classi_carro, 
    marca_carro, 
    modelo_carro, 
    ano_carro, 
    id_combustivel
)
SELECT DISTINCT 
    idCarro,         -- Mantém o identificador original
    classiCarro,     -- Classificação/categoria do veículo
    marcaCarro,      -- Fabricante do veículo
    modeloCarro,     -- Modelo específico
    anoCarro,        -- Ano de fabricação
    idCombustivel    -- Mantém a relação com o tipo de combustível
FROM tb_locacao;     -- Tabela fonte
```

![img carros](etapa_1/img_tabelas/exibicao_carros.jpg)

--- 

Para a tabela `vendedores`:

```sql
INSERT INTO vendedores (
    id_vendedor,        -- Coluna para o identificador único do vendedor
    nome_vendedor,      -- Coluna para o nome completo do vendedor
    sexo_vendedor,      -- Coluna para o indicador de gênero (0=masculino, 1=feminino)
    estado_vendedor     -- Coluna para o estado onde o vendedor atua
)
SELECT DISTINCT         -- DISTINCT garante que cada vendedor seja inserido apenas uma vez
    idVendedor,         -- Dados da coluna de ID do vendedor na tabela original
    nomeVendedor,       -- Nome do vendedor da tabela origem
    sexoVendedor,       -- Indicador de gênero (já codificado como 0 ou 1)
    estadoVendedor      -- Estado de atuação do vendedor
FROM tb_locacao;        -- Tabela fonte dos dados
```

![img vendedores](etapa_1/img_tabelas/exibicao_vendedores.jpg)

---

Finalmente, para a tabela central `locacoes`, que depende de todas as demais:

```sql
-- Inserção na tabela de locações, estabelecendo todas as relações
INSERT INTO locacoes (
    id_locacao, 
    id_cliente, 
    id_carro, 
    id_vendedor, 
    data_locacao, 
    hora_locacao, 
    data_entrega_locacao, 
    hora_entrega_locacao, 
    qtd_diaria_locacao, 
    vlr_diaria_locacao, 
    km_carro
)
SELECT 
    idLocacao, 
    (SELECT id_cliente FROM clientes WHERE clientes.id_cliente = tb_locacao.idCliente) AS id_cliente,
    (SELECT id_carro FROM carros WHERE carros.id_carro = tb_locacao.idCarro) AS id_carro,
    (SELECT id_vendedor FROM vendedores WHERE vendedores.id_vendedor = tb_locacao.idVendedor) AS id_vendedor,
    -- Transformação da data de locação
    SUBSTR(dataLocacao, 1, 4) || '-' || 
    SUBSTR(dataLocacao, 5, 2) || '-' || 
    SUBSTR(dataLocacao, 7, 2) AS data_locacao,  
    horaLocacao, 
    -- Transformação da data de entrega
    SUBSTR(dataEntrega, 1, 4) || '-' || 
    SUBSTR(dataEntrega, 5, 2) || '-' || 
    SUBSTR(dataEntrega, 7, 2) AS data_entrega_locacao,  
    horaEntrega, 
    qtdDiaria, 
    vlrDiaria, 
    kmCarro
FROM tb_locacao;
```
![img vendedores](etapa_1/img_tabelas/exibicao_locacoes.jpg)


<br>

## Principais elementos do código de `INSERT INTO locacoes`

### Subqueries para garantir integridade referencial

Em vez de fazer uma referência direta aos IDs da tabela original, utilizam-se **subqueries** para buscar os IDs correspondentes nas tabelas normalizadas:

```sql
(SELECT id_cliente FROM clientes WHERE clientes.id_cliente = tb_locacao.idCliente) AS id_cliente
```
Esta abordagem garante que só serão inseridos IDs que realmente existem nas tabelas de referência, evitando violações de chave estrangeira.

---

### Transformação de datas

Um ponto crucial é o tratamento das datas. Na tabela original tb_locacao, as datas estavam no formato incorreto **(ex: YYYYMMDD com separadores ausentes).**

A solução aplicada utiliza a função **SUBSTR()** para extrair partes da string da data e as concatena com **||** adicionando os separadores **( - )**:
```sql
SUBSTR(dataLocacao, 1, 4) || '-' || SUBSTR(dataLocacao, 5, 2) || '-' || SUBSTR(dataLocacao, 7, 2)
```
Essa expressão converte, por exemplo, **"20220315"** em **"2022-03-15"**, o que está de acordo com o formato padrão **ISO** para datas no SQL **(YYYY-MM-DD)**.

O mesmo processo é repetido para o campo **dataEntrega**, garantindo consistência no formato de ambas as datas.

---

### Renomeação de campos:

Renomeia os campos da tabela original para corresponder à estrutura da nova tabela normalizada:

-   qtdDiaria → qtd_diaria_locacao
-   vlrDiaria → vlr_diaria_locacao

Isso facilita a manutenção e compreensão do código.


#### <u>Esta solução foi escolhida porque ? </u>:

-   Verifica explicitamente a existência dos registros nas tabelas relacionadas.
-   Corrige o formato das datas, tornando-as compatíveis com o padrão SQL.
-   Mantém a integridade referencial entre todas as tabelas do modelo.

A conversão de datas é **especialmente importante**, pois dados em formato incorreto podem causar problemas graves em consultas, agregações e filtragens futuras. Sua solução não apenas migra os dados, mas também os limpa e formata adequadamente para o novo modelo.


Esta sequência de inserções respeita as dependências entre as tabelas, garantindo que referências (chaves estrangeiras) apontem sempre para registros existentes.

🔗 Clique aqui para acessar o arquivo SQL com os inserts:
[Inserção de dados nas tabelas](etapa_1/img_tabelas/inserindo_dados.sql)

--- 

<br>

## Verificação dos dados
Para verificar se os dados foram inseridos corretamente, utilizei comandos de consulta e contagem:

```sql
-- Consulta básica para visualizar os dados inseridos
SELECT * FROM nome_tabela;

-- Exemplo específico:
SELECT * FROM clientes;
```

<br><br>

Para validar a completude da migração, comparei a quantidade de registros:

```sql
-- Verificando contagem de registros
SELECT COUNT(*) FROM tb_locacao; -- Original - deve mostrar todas as locações
SELECT COUNT(*) FROM locacoes;   -- Nova - deve ter o mesmo número da tabela original

-- Verificando totais por entidade
SELECT COUNT(*) FROM clientes;    -- Deve mostrar o número de clientes únicos
SELECT COUNT(*) FROM carros;      -- Deve mostrar o número de carros únicos
SELECT COUNT(*) FROM vendedores;  -- Deve mostrar o número de vendedores únicos 
SELECT COUNT(*) FROM combustiveis; -- Deve mostrar o número de tipos de combustível
```

<br><br>

Para validar a integridade referencial, verifiquei se todas as locações apontam para entidades válidas:

```sql
-- Verificar se existem locações com referências inválidas
SELECT COUNT(*) FROM locacoes l 
WHERE NOT EXISTS (SELECT 1 FROM clientes c WHERE c.id_cliente = l.id_cliente);
-- Resultado esperado: 0 (zero) - indicando que todas as referências são válidas
```

<br>

Todos os testes confirmaram a manutenção da integridade e completude dos dados.

🔗 Clique aqui para acessar a pasta com as imagens das tabelas:
[Imagens de exibição das tabelas](etapa_1/img_tabelas)

<br><br>



## Benefícios da Normalização Aplicada

A normalização realizada trouxe diversos benefícios:

1. **Eliminação de redundâncias**: Os dados de clientes, carros e vendedores não são mais repetidos
2. **Integridade referencial**: Garantia de que relacionamentos são sempre válidos
3. **Facilidade de manutenção**: Alterações em dados de cliente ou carro refletem automaticamente em todas as locações
4. **Economia de espaço**: Menor uso de armazenamento por eliminar informações duplicadas
5. **Melhoria de performance**: Consultas mais eficientes por trabalhar com tabelas menores e mais focadas
6. **Base sólida para o modelo dimensional**: Estrutura clara facilitará a criação do modelo dimensional na próxima etapa




## Próximos Passos

Com o modelo relacional normalizado implementado, a próxima etapa será a criação do modelo dimensional. O modelo normalizado servirá como uma excelente base para identificar:

- **Tabela fato**: Provavelmente derivada da tabela `locacoes`, contendo as métricas do negócio
- **Tabelas dimensão**: Derivadas das entidades `clientes`, `carros`, `vendedores` e possivelmente uma dimensão de tempo
- **Hierarquias**: Como localização do cliente (país > estado > cidade) e características do carro

A estrutura normalizada facilitará significativamente a criação do modelo dimensional, pois já temos as entidades bem definidas e os relacionamentos estabelecidos.


<br><br><br><br>



# 📊 Modelo Dimensional - Projeto de Data Warehouse

## 🎯 Objetivo

Este modelo dimensional foi desenvolvido para transformar os dados operacionais normalizados da concessionária de veículos em uma estrutura analítica otimizada. O **esquema estrela (star schema)** implementado permite que analistas de negócio e gestores possam responder perguntas críticas como:

   -  Quais são os períodos de maior rentabilidade nas locações?
   -  Como se comportam as preferências dos clientes por região?
   -  Qual é o desempenho de cada vendedor por segmento de veículo?
   -  Quais modelos de veículos geram maior receita por quilômetro rodado?

   Este modelo suporta integração direta com ferramentas de Business Intelligence (BI), permitindo análises multidimensionais e descoberta de insights para decisões estratégicas.


---

## 🧱  Arquitetura do Modelo Dimensional

O modelo foi implementado através de views estrategicamente estruturadas:

- **1 view Fato**: `fato_locacoes`, que centraliza as métricas de locações.
- **4 view Dimensão**: `dim_cliente`, `dim_carro`, `dim_vendedor` e `dim_tempo`, que fornecem contexto descritivo para análises segmentadas.

> Esta abordagem baseada em views oferece flexibilidade para atualização contínua dos dados sem necessidade de processos ETL complexos, mantendo sincronismo automático com as tabelas base do modelo relacional.

📷 Diagrama do Esquema Estrela ![Diagrama do Esquema Estrela](etapa_2/der_dimencional.jpg)

---
<br>

### 📦 View Fato: `fato_locacoes`

A view `fato_locacoes` armazena os eventos de locação e suas métricas quantitativas, derivadas da tabela `locacoes` do modelo relacional.

#### 🔧 Código SQL de Criação

```sql
CREATE VIEW fato_locacoes AS
SELECT
    l.id_locacao,                -- Identificador único da locação (chave primária)
    l.qtd_diaria_locacao,        -- Métrica: quantidade de dias da locação
    l.vlr_diaria_locacao,        -- Métrica: valor cobrado por diária
    l.km_carro,                  -- Métrica: quilometragem do veículo
    l.id_cliente,                -- Chave estrangeira para dim_cliente
    l.id_carro,                  -- Chave estrangeira para dim_carro
    l.id_vendedor,               -- Chave estrangeira para dim_vendedor
    l.data_locacao               -- Chave estrangeira para dim_tempo
FROM locacoes l;                 -- Origem dos dados: tabela normalizada de locações
```

Esta view centraliza todas as métricas relacionadas ao negócio de locações. Ao selecionar apenas os campos relevantes para análise, mantemos a view fato enxuta e focada nas métricas quantitativas e chaves de ligação com as dimensões. As chaves estrangeiras permitem junções com as dimensões para contextualizar as análises.

![viw fato_locacoes](etapa_2/fato_locacoes.jpg)
---
<br>

## 📐 View Dimensão
As views dimensão fornecem atributos descritivos para análises. Foram criadas com base nas entidades do modelo relacional, com a adição da dimensão de tempo.

<br>

#### 🧍‍♂️ Dimensão: dim_cliente

Esta dimensão armazena o perfil completo dos clientes que realizam locações:

```sql
CREATE VIEW dim_cliente AS
SELECT
    id_cliente,             -- Chave primária e surrogate key
    nome_cliente,           -- Nome completo do cliente
    cidade_cliente,         -- Cidade de residência (nível mais baixo da hierarquia geográfica)
    estado_cliente,         -- Estado/UF (nível intermediário da hierarquia geográfica)
    pais_cliente            -- País de origem (nível mais alto da hierarquia geográfica)
FROM clientes;              -- Fonte dos dados: tabela normalizada de clientes
```

Esta dimensão preserva a hierarquia geográfica do cliente (país > estado > cidade), permitindo análises em diferentes níveis de granularidade territorial. Esta estrutura facilita drill-down e roll-up nas ferramentas de BI, permitindo aos analistas navegarem da visão consolidada por país até o detalhe por cidade.

<br>


#### 🚗 Dimensão: dim_carro

Incorpora todos os atributos relevantes dos veículos, incluindo detalhes técnicos:

```sql
CREATE VIEW dim_carro AS
SELECT
    c.id_carro,             -- Identificador único do veículo (chave primária)
    c.classi_carro,         -- Classificação/categoria do veículo (econômico, luxo, etc.)
    c.marca_carro,          -- Fabricante do veículo (parte da hierarquia do produto)
    c.modelo_carro,         -- Modelo específico (detalhe da hierarquia do produto)
    c.ano_carro,            -- Ano de fabricação (permite análises temporais da frota)
    comb.tipo_combustivel   -- Tipo de combustível (atributo para segmentação por matriz energética)
FROM carros c               -- Fonte principal dos dados
JOIN combustiveis comb      -- Junção para obter a descrição do combustível
  ON c.id_combustivel = comb.id_combustivel;  -- Condição de junção
```

Esta dimensão inclui um JOIN com a tabela de combustíveis para desnormalizar o tipo de combustível, tornando-o diretamente disponível na dimensão sem necessidade de junções adicionais nas consultas analíticas. A dimensão preserva a hierarquia do produto (marca > modelo) e inclui atributos importantes para segmentação como ano e tipo de combustível.

<br>

#### 🧑‍💼 Dimensão: dim_vendedor

Contém informações sobre os profissionais responsáveis pelas locações:

```sql
CREATE VIEW dim_vendedor AS
SELECT
    id_vendedor,            -- Identificador único do vendedor (chave primária)
    nome_vendedor,          -- Nome completo para identificação em relatórios
    sexo_vendedor,          -- Indicador de gênero (0=masculino, 1=feminino) para análise demográfica
    estado_vendedor         -- Estado onde o vendedor atua (regionalização da força de vendas)
FROM vendedores;            -- Fonte dos dados: tabela normalizada de vendedores
```

Esta dimensão permite análises de desempenho por vendedor, segmentações demográficas por gênero e análises regionais por estado de atuação. A simplicidade da estrutura facilita o uso em consultas analíticas sem comprometer a riqueza das informações disponíveis.

<br>

### Imagens das Tabelas no Modelo Dimensional

> ⚠️ **Nota:** Nem todas as tabelas do modelo dimensional possuem imagens na documentação.

As tabelas `Cliente`, `Carro` e `Vendedor` no modelo dimensional possuem estrutura **idêntica** às suas equivalentes no modelo relacional.  
Por isso, optei por **não repetir suas imagens**, evitando **redundância** na documentação.

Por outro lado, as tabelas `dim_data` e `fato_locacoes` representam a **principal diferença** entre os modelos.  
Elas são exclusivas do modelo dimensional e foram projetadas especificamente para facilitar a **análise de dados**.

✅ **Por esse motivo, apenas essas duas tabelas tiveram suas imagens incluídas**, destacando sua estrutura única e o papel que desempenham no contexto analítico.


<br>

#### 🕒 Dimensão: dim_tempo

Permite análises temporais, com atributos como dia, mês, ano e períodos:

```sql
CREATE VIEW dim_data AS 
SELECT DISTINCT
    data_locacao AS id_data,                           -- Data completa como chave primária
    SUBSTR(data_locacao, 9, 2) AS dia,                 -- Extração do dia (DD) da data
    SUBSTR(data_locacao, 6, 2) AS mes,                 -- Extração do mês (MM) da data
    SUBSTR(data_locacao, 1, 4) AS ano,                 -- Extração do ano (YYYY) da data
    
    -- Conversão do dia da semana numérico para textual
    CASE strftime('%w', data_locacao)
        WHEN '0' THEN 'Domingo'                        -- Dia 0 = Domingo
        WHEN '1' THEN 'Segunda'                        -- Dia 1 = Segunda-feira
        WHEN '2' THEN 'Terça'                          -- Dia 2 = Terça-feira
        WHEN '3' THEN 'Quarta'                         -- Dia 3 = Quarta-feira
        WHEN '4' THEN 'Quinta'                         -- Dia 4 = Quinta-feira
        WHEN '5' THEN 'Sexta'                          -- Dia 5 = Sexta-feira
        WHEN '6' THEN 'Sábado'                         -- Dia 6 = Sábado
    END AS dia_semana,                                 -- Nome do dia da semana
    
    -- Conversão do número do mês para nome por extenso
    CASE
        WHEN SUBSTR(data_locacao, 6, 2) = '01' THEN 'Janeiro'
        WHEN SUBSTR(data_locacao, 6, 2) = '02' THEN 'Fevereiro'
        WHEN SUBSTR(data_locacao, 6, 2) = '03' THEN 'Março'
        WHEN SUBSTR(data_locacao, 6, 2) = '04' THEN 'Abril'
        WHEN SUBSTR(data_locacao, 6, 2) = '05' THEN 'Maio'
        WHEN SUBSTR(data_locacao, 6, 2) = '06' THEN 'Junho'
        WHEN SUBSTR(data_locacao, 6, 2) = '07' THEN 'Julho'
        WHEN SUBSTR(data_locacao, 6, 2) = '08' THEN 'Agosto'
        WHEN SUBSTR(data_locacao, 6, 2) = '09' THEN 'Setembro'
        WHEN SUBSTR(data_locacao, 6, 2) = '10' THEN 'Outubro'
        WHEN SUBSTR(data_locacao, 6, 2) = '11' THEN 'Novembro'
        WHEN SUBSTR(data_locacao, 6, 2) = '12' THEN 'Dezembro'
    END AS nome_mes,                                   -- Nome do mês por extenso

    -- Agrupamento de meses em trimestres
    CASE
        WHEN SUBSTR(data_locacao, 6, 2) IN ('01', '02', '03') THEN '1º Trimestre'  -- Jan-Mar
        WHEN SUBSTR(data_locacao, 6, 2) IN ('04', '05', '06') THEN '2º Trimestre'  -- Abr-Jun
        WHEN SUBSTR(data_locacao, 6, 2) IN ('07', '08', '09') THEN '3º Trimestre'  -- Jul-Set
        WHEN SUBSTR(data_locacao, 6, 2) IN ('10', '11', '12') THEN '4º Trimestre'  -- Out-Dez
    END AS trimestre                                   -- Agrupamento trimestral para análises fiscais
FROM locacoes;                                         -- Fonte: datas disponíveis na tabela de locações
```

Esta dimensão de tempo é fundamental para análises temporais em qualquer modelo dimensional. Ela permite agrupar dados por diferentes granularidades de tempo (dia, mês, trimestre, ano) e oferece tanto valores numéricos (para ordenação) quanto textuais (para exibição). A função `DISTINCT` garante que cada data apareça apenas uma vez na dimensão, mesmo que existam múltiplas locações na mesma data.

<br>

📷 Imagem da Dimensão Tempo

![Imagem da Dimensão Tempo](etapa_2/dim_data.jpg)


--- 
<br><br>

### 🚀 Benefícios do Modelo Dimensional

✅ **Desempenho otimizado**: Consultas rápidas para relatórios e dashboards graças à estrutura desnormalizada e focada em análise.

✅ **Simplicidade**: Estrutura intuitiva para analistas e ferramentas de BI, com dimensões claramente definidas ao redor da tabela fato.

✅ **Flexibilidade**: Suporta agregações por tempo, localização, vendedor ou tipo de carro através das diversas dimensões disponíveis.

✅ **Escalabilidade**: Facilita a integração com pipelines de ETL e ferramentas de visualização como Power BI, Tableau ou Looker.

--- 

<br><br>

## 🛠️ Ferramentas Utilizadas

### <img src="etapa_1/img_tabelas/logo_DBeaver.jpg" width="40"/> DBeaver  
Utilizado para executar comandos SQL e visualizar o banco de dados de forma prática.

---

### <img src="etapa_1/img_tabelas/logo_mermaid.live.png" width="40"/> Mermaid Live Editor  
Usado para desenhar o diagrama relacional (DER) de maneira simples e intuitiva no navegador.

### <img src="https://code.visualstudio.com/assets/images/code-stable.png" width="40"/> Visual Studio Code  
Editor de código onde foi escrita a documentação e os arquivos `.sql`.

---

### <img src="https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png" width="40"/> Git & GitHub  
Utilizados para controle de versão e hospedagem do projeto de forma organizada.

---
