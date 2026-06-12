

E01:
    SELECT cod, titulo, autor, editora, valor, publicacao, edicao, idioma
    FROM LIVRO
    WHERE publicacao > '2014-12-31'
    ORDER BY cod ASC;


E02:
    SELECT titulo, valor
    FROM LIVRO
    ORDER BY valor DESC
    LIMIT 10;


E03:
    SELECT 
        COUNT(L.cod) AS quantidade,
        E.nome,
        D.estado,
        D.cidade
    FROM 
        EDITORA E
    JOIN 
        LIVRO L ON E.codEditora = L.editora
    JOIN 
        ENDERECO D ON E.endereco = D.codEndereco
    GROUP BY 
        E.codEditora, E.nome, D.estado, D.cidade
    ORDER BY 
        quantidade DESC
    LIMIT 5;


E04:
    **Consulta com Problema de Acentuação no SQLite**
    A seguinte query SQL não está sendo aceita pela plataforma Udemy, embora seu resultado seja corretamente obtido no ambiente DBeaver.
    A divergência ocorre devido à presença de caracteres acentuados em alguns valores da coluna nome, o que pode comprometer a interpretação das 
    strings no SQLite utilizado pela Udemy.

    Uma possível solução seria aplicar a função REPLACE para remover os acentos. No entanto, isso altera a forma original dos nomes, 
    podendo impactar sua pronúncia ou identidade.


    SELECT
        A.nome,
        A.codAutor,
        A.nascimento,
        COUNT(L.cod) AS quantidade
    FROM 
        AUTOR A
    LEFT JOIN 
        LIVRO L ON A.codAutor = L.autor
    GROUP BY 
        A.codAutor, A.nome, A.nascimento
    ORDER BY 
        A.nome ASC;


E05:
    SELECT DISTINCT A.nome
    FROM AUTOR A
    INNER JOIN LIVRO L 
        ON A.codAutor = L.autor
    INNER JOIN EDITORA E 
        ON L.editora = E.codEditora
    INNER JOIN ENDERECO END 
        ON E.endereco = END.codEndereco
    WHERE UPPER(END.estado) NOT IN ('PARANÁ', 'PARANA', 'SANTA CATARINA', 'RIO GRANDE DO SUL') 
    ORDER BY A.nome ASC;


E06:
    SELECT 
        A.codAutor,
        A.nome,
        COUNT(L.cod) AS quantidade_publicacoes
    FROM 
        AUTOR A
    JOIN 
        LIVRO L ON A.codAutor = L.autor
    GROUP BY 
        A.codAutor, A.nome
    ORDER BY 
        quantidade_publicacoes DESC
    LIMIT 1;


e07:
    SELECT 
        A.nome
    FROM 
        AUTOR A
    LEFT JOIN 
        LIVRO L ON A.codAutor = L.autor
    WHERE 
        L.cod IS NULL
    ORDER BY 
        A.nome ASC;
    











