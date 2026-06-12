-- EXERCÍCIOS ######################################################################

-- (Exercício 1) Calcule quantos salários mínimos ganha cada cliente da tabela 
-- sales.customers. Selecione as colunas de: email, income e a coluna calculada "salários mínimos"
-- Considere o salário mínimo igual à R$1200
Select 
	email, 
	income,
	ROUND(income / 1200) AS "salários minimos"
FROM sales.customers
ORDER BY income;



-- (Exercício 2) Na query anterior acrescente uma coluna informando TRUE se o cliente
-- ganha acima de 5 salários mínimos e FALSE se ganha 4 salários ou menos.
-- Chame a nova coluna de "acima de 4 salários"

Select 
	email, 
	income,
	ROUND(income / 1200) AS "salários minimos",
	(income / 1200) > 5 AS "acima de 4 salarios"
FROM sales.customers
ORDER BY income;


-- (Exercício 3) Na query anterior filtre apenas os clientes que ganham entre
-- 4 e 5 salários mínimos. Utilize o comando BETWEEN
Select email, income
FROM sales.customers
WHERE (income / 1200.0, 2) BETWEEN 4 and 5 -- o n°2 é para aredondar as o N° 
ORDER BY income;


-- (Exercício 4) Selecine o email, cidade e estado dos clientes que moram no estado de 
-- Minas Gerais e Mato Grosso. 
SELECT email, city, state
FROM sales.customers
WHERE state in ('MG', 'MT');


-- (Exercício 5) Selecine o email, cidade e estado dos clientes que não 
-- moram no estado de São Paulo.
SELECT email, city, state
FROM sales.customers
WHERE state != 'SP';


-- (Exercício 6) Selecine os nomes das cidade que começam com a letra Z.
-- Dados da tabela temp_table.regions
SELECT city
FROM sales.customers
WHERE city like 'Z%';
