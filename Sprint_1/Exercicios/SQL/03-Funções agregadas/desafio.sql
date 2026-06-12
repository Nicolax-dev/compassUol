-- EXERCÍCIOS ########################################################################

-- (Exercício 1) Conte quantos clientes da tabela sales.customers tem menos de 30 anos
SELECT 
	COUNT (customer_id)
FROM sales.customers
WHERE birth_date < '1995-01-01';



-- (Exercício 2) Informe a idade do cliente mais velho e mais novo da tabela sales.customers

SELECT
	MAX (birth_date),
	MIN (birth_date)
FROM sales.customers;



-- (Exercício 3) Selecione todas as informações do cliente mais rico da tabela sales.customers
-- (possívelmente a resposta contém mais de um cliente)

SELECT *
FROM sales.customers
WHERE score = (
	SELECT MAX (score)
	FROM sales.customers
)



-- (Exercício 4) Conte quantos veículos de cada marca tem registrado na tabela sales.products
-- Ordene o resultado pelo nome da marca
SELECT 
	brand,
	COUNT (*) AS "Total Veiculos" 
FROM sales.products
GROUP BY brand
ORDER BY brand;




-- (Exercício 5) Conte quantos veículos existem registrados na tabela sales.products
-- por marca e ano do modelo. Ordene pela nome da marca e pelo ano do veículo
SELECT
	brand,
	model_year,
	COUNT (*) AS "Total Veiculos"
FROM sales.products
GROUP BY brand, model_year
ORDER BY brand, model_year;


-- (Exercício 6) Conte quantos veículos de cada marca tem registrado na tabela sales.products
-- e mostre apenas as marcas que contém mais de 10 veículos registrados
SELECT
	brand,
	COUNT (*) AS "Total Veiculos"
FROM sales.products
GROUP BY brand
HAVING COUNT (*) > 10;


