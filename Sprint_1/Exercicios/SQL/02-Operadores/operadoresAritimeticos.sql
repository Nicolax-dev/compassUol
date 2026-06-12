-- PARA QUE SERVE ##################################################################
-- Servem para executar operações matemáticas
-- Muito utilizados para criar colunas calculadas


-- TIPOS ###########################################################################
-- +
-- -
-- *
-- /
-- ^
-- %
-- || --> não é um operador aritmético


-- EXEMPLOS ########################################################################

-- (Exemplo 1) Criação de coluna calculada
-- Crie uma coluna contendo a idade do cliente da tabela sales.customers
select
	email,
	birth_date,
	(current_date - birth_date) / 365 as idade_do_cliente
from sales.customers

select
	email,
	birth_date,
	(current_date - birth_date) / 365 as "idade do cliente" -- aqui precisa de "" pois contem espaços entre os nomes
from sales.customers


-- (Exemplo 2) Utilização da coluna calculada nas queries
-- Liste os 10 clientes mais novos da tabela customers

select
	email,
	birth_date,
	(current_date - birth_date) / 365 as "idade do cliente" 
from sales.customers
order by "idade do cliente"


-- (Exemplo 3) Criação de coluna calculada com strings 
-- Crie a coluna "nome_completo" contendo o nome completo do cliente
select
	first_name || ' ' || last_name as nome_completo
from sales.customers


-- RESUMO ##########################################################################
-- (1) Operadores aritméticos são usados para fazer contas matemáticas nas queries:
--     +, -, *, /, ^, %

-- (2) OP aritimeticos, são muito usados para criar colunas calculadas (ex: idade, total_venda, etc).

-- (3) Use "AS" para dar um nome (alias) à nova coluna calculada.

-- (4) Quando o alias contém espaços, use aspas duplas:
--     AS "idade do cliente"

-- (5) Para juntar (concatenar) textos/strings, usamos o operador:
--     ||

-- (6) Consulte a documentação do SQL para revisar os operadores disponíveis.
