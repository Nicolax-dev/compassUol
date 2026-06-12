CREATE VIEW fato_locacoes AS
SELECT
    l.id_locacao,
    l.qtd_diaria_locacao,
    l.vlr_diaria_locacao,
    l.km_carro,
    l.id_cliente,
    l.id_carro,
    l.id_vendedor,
    l.data_locacao
FROM locacoes l;

select * from fato_locacoes;
---------------------------------------------------------------------------------------

CREATE VIEW dim_cliente AS
SELECT
    id_cliente,
    nome_cliente,
    cidade_cliente,
    estado_cliente,
    pais_cliente
FROM clientes;

select * from dim_cliente;
---------------------------------------------------------------------------------------
-- OBS: como carro importa Combustiveis não preciso criar um dim para ele
CREATE VIEW dim_carro AS
SELECT
    c.id_carro,
    c.classi_carro,
    c.marca_carro,
    c.modelo_carro,
    c.ano_carro,
    comb.tipo_combustivel
FROM carros c
JOIN combustiveis comb ON c.id_combustivel = comb.id_combustivel;

select * from dim_carro;
---------------------------------------------------------------------------------------

CREATE VIEW dim_vendedor AS
SELECT
    id_vendedor,
    nome_vendedor,
    sexo_vendedor,
    estado_vendedor
FROM vendedores;

select * from dim_vendedor;
---------------------------------------------------------------------------------------

CREATE VIEW dim_data AS 
SELECT DISTINCT
    data_locacao AS id_data,
    SUBSTR(data_locacao, 9, 2) AS dia,  -- Pega o dia diretamente
    SUBSTR(data_locacao, 6, 2) AS mes,  -- Pega o mês diretamente
    SUBSTR(data_locacao, 1, 4) AS ano,  -- Pega o ano diretamente
    -- Lógica para o dia da semana
    CASE strftime('%w', data_locacao)
        WHEN '0' THEN 'Domingo'
        WHEN '1' THEN 'Segunda'
        WHEN '2' THEN 'Terça'
        WHEN '3' THEN 'Quarta'
        WHEN '4' THEN 'Quinta'
        WHEN '5' THEN 'Sexta'
        WHEN '6' THEN 'Sábado'
    END AS dia_semana,
    -- Lógica para o nome do mês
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
    END AS nome_mes,

    -- Lógica para os trimestres
    CASE
        WHEN SUBSTR(data_locacao, 6, 2) IN ('01', '02', '03') THEN '1º Trimestre'
        WHEN SUBSTR(data_locacao, 6, 2) IN ('04', '05', '06') THEN '2º Trimestre'
        WHEN SUBSTR(data_locacao, 6, 2) IN ('07', '08', '09') THEN '3º Trimestre'
        WHEN SUBSTR(data_locacao, 6, 2) IN ('10', '11', '12') THEN '4º Trimestre'
    END AS trimestre
FROM locacoes;

select * from dim_data;

----------------------------------------------------------


