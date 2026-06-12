-- PARA QUE SERVE ##################################################################
-- Serve para ordenar a seleção de acordo com uma regra definida pelo usuário


-- SINTAXE #########################################################################
	-- select coluna_1, coluna_2, coluna_3
	-- from schema_1.tabela_1
	-- where condição_x=true
	-- order by coluna_1


-- EXEMPLOS ########################################################################

-- (Exemplo 1) Ordenação de valores numéricos
-- Liste produtos da tabela products na ordem crescente com base no preço
SELECT products, price
FROM sales.products
ORDER BY price;

-- (Exemplo 2) Ordenação de texto
-- Liste os estados distintos da tabela customers na ordem crescente
SELECT DISTINCT state 
FROM sales.customers
ORDER BY state;

-- RESUMO ##########################################################################
-- (1) Comando utilizado pxara ordenar a seleção de acordo com uma regra definida
	-- ORDER BY
-- (2) Por padrão o comando ordena na ordem crescente(ASC)	. Para mudar para a ordem 
-- decrescente usar o comando (DESC).
	-- SIM exatamente
-- (3) No caso de strings a ordenação será seguirá a ordem alfabetica
	-- SIM : ASC(A -> Z) DESC(Z -> A)



