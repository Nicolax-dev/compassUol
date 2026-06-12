-- EXERCÍCIOS ########################################################################

-- (Exercício 1) Identifique quais as marcas de veículo mais visitada na tabela sales.funnel

SELECT * FROM sales.funnel;
SELECT DISTINCT  brand FROM sales.products;

SELECT 
	prod.brand,
	COUNT (fun.visit_page_date) AS visitas
FROM sales.funnel AS fun
LEFT JOIN sales.products AS prod
	ON fun.product_id = prod.product_id
GROUP BY prod.brand
ORDER BY visitas DESC; 


-- (Exercício 2) Identifique quais as lojas de veículo mais visitadas na tabela sales.funnel

SELECT * FROM sales.funnel;
SELECT * FROM sales.stores;

SELECT
 lj.store_name,
 lj.store_id,
 COUNT(fun.visit_page_date) AS visitas
FROM sales.funnel AS fun
LEFT JOIN sales.stores AS lj
	ON fun.store_id = lj.store_id
GROUP BY lj.store_name, lj.store_id
ORDER BY  visitas DESC;


-- (Exercício 3) Identifique quantos clientes moram em cada tamanho de cidade (o porte da cidade
-- consta na coluna "size" da tabela temp_tables.regions)

SELECT * FROM temp_tables.regions;
SELECT * FROM sales.customers;



SELECT 
	reg.city,
	reg.size,
	-- Aqui conta o user somente se a city ter um nome, se ela n ter, não vai conta 
	-- mesmo com ele morando nessa city, pois a cit n tem um nome MAS esse nome é NULL(n existe)
	-- ai quandp for compara: ON LOWER(users.city) = LOWER(reg.city) 
	-- retorna erro pois: NULL é diferende de "santos"
		COUNT(users.city) AS qtd_pessoas  FROM sales.customers AS users
LEFT JOIN temp_tables.regions AS reg
	ON LOWER(users.city) = LOWER(reg.city) 
	AND LOWER(users.state) = LOWER(reg.state)
GROUP BY reg.city, reg.size
ORDER BY qtd_pessoas DESC;






