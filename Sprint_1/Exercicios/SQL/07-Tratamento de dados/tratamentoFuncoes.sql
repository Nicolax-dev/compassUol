-- PARA QUE SERVEM #################################################################
-- Servem para criar comandos personalizados de scripts usados recorrentemente.


-- EXEMPLOS ########################################################################

-- (Exemplo 1) Crie uma função chamada DATEDIFF para calcular a diferença entre
-- duas datas em dias, semanas, meses, anos

select (current_date - '2006-04-03')
select (current_date - '2018-06-01')/7
select (current_date - '2018-06-01')/30
select (current_date - '2018-06-01')/365

select datediff('weeks', '2018-06-01', current_date)  -- DATEDIIF N existe por isso n funciona


-- Criando uma FUNÇÂO ⬇
-- Uma vez criada a função pode apagala pois fica salva no pgADMIN

create function datediff(unidade varchar, data_inicial date, data_final date)
returns integer 
language sql 
as 
	$$
		select 
			case 
				when unidade in ('d', 'day', 'days') then (data_final - data_inicial)
				when unidade in ('w', 'week', 'weeks') then (data_final - data_inicial) / 7 
				when unidade in ('m', 'month', 'months') then (data_final - data_inicial) / 30
				when unidade in ('y', 'year', 'years') then (data_final - data_inicial) / 365
				end as diferenca  
	$$

select datediff('day', '2024-04-14', current_date)  -- agora como a funtion foi criada funciona 


-- (Exemplo 2) Delete a função DATEDIFF criada no exercício anterior

drop function datediff




-- RESUMO ##########################################################################
-- (1) Para criar funções, utiliza-se o comando CREATE FUNCTION
-- (2) Para que o comando funcione é obrigatório informar (a) quais as unidades dos 
-- INPUTS (b) quais as unidades dos OUTPUTS e (c) em qual linguagem a função será escrita
-- (3) O script da função deve estar delimitado por $$
-- (4) Para deletar uma função utiliza-se o comando DROP FUNCTION

