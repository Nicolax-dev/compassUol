-- EXERCÍCIOS ########################################################################

-- (Exercício 1) Crie uma coluna calculada com o número de visitas realizadas por cada
-- cliente da tabela sales.customers

with qtd_visita AS (
	SELECT 
		customer_id,
		COUNT(visit_page_date) AS visita_site
	FROM sales.funnel
	GROUP BY customer_id
)

SELECT 
	fun.customer_id,
	qtd_visita.visita_site AS "QTD de visita ao Site"
FROM sales.funnel AS fun 
LEFT JOIN qtd_visita
	ON fun.customer_id = qtd_visita.customer_id
ORDER BY qtd_visita.visita_site DESC

------------------------------------------------------------------------------------------------------------   

SELECT 
	cus.customer_id,
	COUNT(funnel.visit_page_date) AS  qtd_visita
FROM sales.customers AS cus 
LEFT JOIN sales.funnel
	ON cus.customer_id = funnel.customer_id
GROUP BY cus.customer_id 
ORDER BY qtd_visita DESC
