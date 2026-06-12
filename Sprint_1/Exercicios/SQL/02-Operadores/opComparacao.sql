-- PARA QUE SERVE ##################################################################
-- Servem para comparar dois valores, retornando TRUE ou FALSE.
-- Muito utilizados em conjunto com o comando WHERE para filtrar linhas em consultas.
-- Também são úteis para criar colunas do tipo "flag" (verdadeiro/falso).


-- TIPOS ###########################################################################
-- =   -> igual a
-- >   -> maior que
-- <   -> menor que
-- >=  -> maior ou igual a
-- <=  -> menor ou igual a
-- <>  -> diferente de (alternativa ao !=)


-- EXEMPLOS ########################################################################

-- (Exemplo 1) Uso de operadores em uma coluna flag (sem WHERE)
-- Crie uma coluna que indique TRUE se o cliente for CLT
SELECT
    customer_id,
    first_name,
    professional_status,
    professional_status = 'CLT' AS eh_clt
FROM sales.customers;

-- (Exemplo 2) Uso de operadores com WHERE
-- Liste apenas os clientes que são CLT
SELECT
    customer_id,
    first_name,
    professional_status
FROM sales.customers
WHERE professional_status = 'CLT';

-- (Exemplo 3) Uso de operadores com números
-- Liste os clientes com mais de 30 anos (baseado na data de nascimento)
SELECT
    customer_id,
    email,
    birth_date,
    (current_date - birth_date) / 365 AS idade,
    (current_date - birth_date) / 365 > 30 AS mais_de_30
FROM sales.customers;


-- RESUMO ##########################################################################
-- (1) Operadores de comparação retornam: TRUE ou FALSE.
-- (2) Muito utilizados com WHERE para filtrar dados nas consultas.
-- (3) Também usados para criar colunas do tipo flag (ex: é_clt, mais_de_30).
		-- flag é uma coluna que indica uma condição como verdadeira ou falsa
-- (4) Principais operadores: =, >, <, >=, <=, <> (diferente).
-- (5) Use o operador que mais se adequa à sua condição lógica.
