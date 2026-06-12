-- Criando o Banco
CREATE DATABASE meubanco

-- Criando a tabela 
CREATE EXTERNAL TABLE IF NOT EXISTS cloudfront_logs (
  nome STRING,
  sexo STRING,
  total INT,
  ano INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION 's3://lab-s3/dados/';


-- Teste fonecido pela Compasso
select nome from meubanco.cloudfront_logs where ano = 1999 order by total limit 15;


-- Pegar 3 nomes mais utilizado por Decada.
SELECT
  decada,
  nome,
  sexo,
  total_nome
FROM (
  SELECT
    (ano / 10) * 10 AS decada,
    nome,
    sexo,
    SUM(total) AS total_nome,
    ROW_NUMBER() OVER (PARTITION BY (ano / 10) * 10 ORDER BY SUM(total) DESC) AS rank_nome
  FROM cloudfront_logs
  WHERE ano >= 1950
  GROUP BY (ano / 10) * 10, nome, sexo
) AS ranked_names
WHERE rank_nome <= 3
ORDER BY decada, rank_nome
limit 3;
