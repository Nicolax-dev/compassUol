-- (Query 1) Receita, leads, conversão e ticket médio mês a mês
-- Colunas: mês, leads (#), vendas (#), receita (k, R$), conversão (%), ticket médio (k, R$)
WITH 
    leads AS (
        SELECT 
            date_trunc('month', visit_page_date)::date AS visit_page_month,
            count(*) AS visit_page_count
        FROM sales.funnel
        GROUP BY visit_page_month
    ),
    payments AS (
        SELECT 
            date_trunc('month', paid_date)::date AS paid_month,
            count(fun.paid_date) AS paid_count,
            sum(pro.price * (1 + fun.discount)) AS receita
        FROM sales.funnel AS fun
        LEFT JOIN sales.products AS pro
            ON fun.product_id = pro.product_id
        WHERE fun.paid_date IS NOT NULL
        GROUP BY paid_month
    )

SELECT 
    leads.visit_page_month AS "mês",
    leads.visit_page_count AS "leads (#)",
    payments.paid_count AS "vendas (#)",
    (payments.receita / 100) AS "receita (k, R$)",
    (payments.paid_count::FLOAT / leads.visit_page_count::FLOAT) AS "conversão (%)",
    (payments.receita / payments.paid_count / 1000) AS "ticket médio (k, R$)"
FROM leads
LEFT JOIN payments
    ON leads.visit_page_month = payments.paid_month
ORDER BY leads.visit_page_month;

-- (Query 2) Estados que mais venderam
-- Colunas: país, estado, vendas (#)


-- (Query 3) Marcas que mais venderam no mês
-- Colunas: marca, vendas (#)

-- (Query 4) Lojas que mais venderam
-- Colunas: loja, vendas (#)


-- (Query 5) Dias da semana com maior número de visitas ao site
-- Colunas: dia_semana, dia da semana, visitas (#)
