
-- ETAPA_1 

SELECT 
    l.cod AS CodLivro, 
    l.titulo AS Titulo, 
    l.autor AS CodAutor, 
    a.nome AS NomeAutor, 
    l.valor AS Valor, 
    l.editora AS CodEditora, 
    e.nome AS NomeEditora
FROM 
    LIVRO l
    JOIN AUTOR a ON l.autor = a.codAutor
    JOIN EDITORA e ON l.editora = e.codEditora
ORDER BY 
    l.valor DESC
LIMIT 10;


----------------------------------------------------------


-- ETAPA_2


SELECT 
    e.codEditora AS CodEditora, 
    e.nome AS NomeEditora, 
    COUNT(l.cod) AS QuantidadeLivros
FROM 
    EDITORA e
    JOIN LIVRO l ON e.codEditora = l.editora
GROUP BY 
    e.codEditora, e.nome
ORDER BY 
    COUNT(l.cod) DESC
LIMIT 5;