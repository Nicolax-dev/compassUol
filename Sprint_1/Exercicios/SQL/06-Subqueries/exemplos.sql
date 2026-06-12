-- EXEMPLOS ########################################################################

-- (Exemplo 1) Análise de recorrência dos leads
-- Calcule o volume de visitas por dia ao site separado por 1ª visita e demais visitas

WITH primeira_visita as (
	SELECT
		customer_id,
		MIN(visit_page_date) AS visita_1 
	FROM sales.funnel
	GROUP BY customer_id 
)

SELECT
	fun.visit_page_date,
	(fun.visit_page_date <> primeira_visita.visita_1) AS led_recorrente,
	COUNT(*)
FROM sales.funnel AS fun
LEFT JOIN primeira_visita
	ON fun.customer_id = primeira_visita.customer_id
GROUP BY fun.visit_page_date, led_recorrente
ORDER BY fun.visit_page_date DESC, led_recorrente;
	
-- (Exemplo 2) Análise do preço versus o preço médio
-- Calcule, para cada visita ao site, quanto o preço do um veículo visitado pelo cliente
-- estava acima ou abaixo do preço médio dos veículos daquela marca 
-- (levar em consideração o desconto dado no veículo)

WITH preco_medio AS (
	SELECT 
		brand,
		AVG(price) as preco_medio_marca
	FROM sales.products
	GROUP  BY brand
)


SELECT 
	fun.visit_id,
	fun.visit_page_date,
	prod.brand,
	(prod.price * (1+fun.discount)) AS preco_final,
	preco_medio.preco_medio_marca,
	((prod.price * (1+fun.discount)) - preco_medio.preco_medio_marca) AS preco_VS_preco_media
	
FROM sales.funnel AS fun
LEFT JOIN sales.products AS prod
	ON fun.product_id = prod.product_id
LEFT JOIN preco_medio
	ON prod.brand = preco_medio.brand  















