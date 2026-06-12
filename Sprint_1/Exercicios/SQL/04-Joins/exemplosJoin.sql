-- EXERCÍCIOS ########################################################################

-- (Exemplo 1) Identifique qual é o status profissional mais frequente nos clientes 
-- que compraram automóveis no site
SELECT 
	cus.professional_status,
	fun.paid_date
FROM sales.customers AS cus
LEFT JOIN sales.funnel AS fun
	ON cus.customer_id = fun.customer_id
GROUP BY cus.professional_status, fun.paid_date
ORDER BY  cus.professional_status

-- (Exemplo 2) Identifique qual é o gênero mais frequente nos clientes que compraram
-- automóveis no site. Obs: Utilizar a tabela temp_tables.ibge_genders
 SELECT * from temp_tables.ibge_genders;
 SELECT first_name from sales.customers;

 SELECT
 	ibge.gender,
	COUNT (ibge.gender) AS "qtd genero",
	COUNT (fun.paid_date) "qtd de compra por genero"
 FROM sales.customers AS cus
 LEFT JOIN temp_tables.ibge_genders AS ibge
 	ON LOWER (cus.first_name) = LOWER (ibge.first_name)
 LEFT JOIN sales.funnel AS fun 
  	ON fun.customer_id = cus.customer_id
GROUP BY ibge.gender;


-- (Exemplo 3) Identifique de quais regiões são os clientes que mais visitam o site
-- Obs: Utilizar a tabela temp_tables.regions

select * from sales.customers limit 10;
select * from sales.funnel limit 10;
SELECT * from temp_tables.regions limit 10;

SELECT 
	regi.region,
	COUNT (fun.visit_page_date) AS qtd_visita
FROM sales.customers AS cus
LEFT JOIN temp_tables.regions AS regi
	ON  LOWER (cus.state) = LOWER (regi.state) 
	AND LOWER (cus.city) = LOWER (regi.city)
LEFT JOIN sales.funnel AS fun
 	ON cus.customer_id = fun.customer_id 
GROUP BY regi.region
ORDER BY qtd_visita DESC;





