-- PARA QUE SERVE ##################################################################
-- Serve para filtrar linhas da seleção por uma coluna agrupada


-- EXEMPLOS ########################################################################

-- (Exemplo 1) seleção com filtro no HAVING 
-- Calcule o nº de clientes por estado filtrando apenas estados acima de 100 clientes
select 
    state, 
    count(*) as clientes
from sales.customers
-- WHERE linhas > 100
group by state
HAVING count (*) > 100 
ORDER BY linhas DESC;

-- OBS: 
--	O uso do WHERE não vai funcinar porconta da ordem de execução do SQL:
		-- Ordem	Cláusula	O que faz
		-- 1	FROM	Define de qual tabela os dados virão
		-- 2	WHERE	Filtra as linhas antes da agregação
		-- 3	GROUP BY	Agrupa os dados (necessário para usar funções como COUNT, SUM, etc.)
		-- 4	HAVING	Filtra os grupos agregados (após o GROUP BY)
		-- 5	SELECT	Escolhe o que vai aparecer no resultado final
		-- 6	ORDER BY	Ordena os resultados finais
		-- 7	LIMIT	(opcional) Limita a quantidade de linhas mostradas


		

select 
    state, 
    count(*) as clientes
from sales.customers
WHERE state <> 'MG'  -- state DIFERENTE( <> ) de 'MG'
group by state
HAVING count (*) > 100 
ORDER BY clientes DESC;




-- RESUMO ##########################################################################
-- (1) Tem a mesma função do WHERE mas pode ser usado para filtrar os resultados 
-- das funções agregadas enquanto o WHERE possui essa limitação
-- (2) A função HAVING também pode filtrar colunas não agregadas








