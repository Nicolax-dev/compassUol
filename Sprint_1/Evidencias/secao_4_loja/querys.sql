



E08:
    SELECT 
        V.cdvdd, 
        V.nmvdd
    FROM TBVENDEDOR V
    JOIN TBVENDAS VD 
        ON V.cdvdd = VD.cdvdd
    WHERE VD.status = 'Concluído'
    GROUP BY V.cdvdd, V.nmvdd
    ORDER BY COUNT(*) DESC
    limit 1;


E09:
    SELECT 
        VD.cdpro, 
        VD.nmpro
    FROM TBVENDAS VD
    WHERE VD.status = 'Concluído'
    AND VD.dtven BETWEEN '2014-02-03' AND '2018-02-02'
    GROUP BY VD.cdpro, VD.nmpro, VD.status
    ORDER BY SUM(VD.qtd) DESC
    limit 1


E10:
    SELECT 
        V.nmvdd AS vendedor,
        ROUND(SUM(VS.qtd * VS.vrunt), 2) AS valor_total_vendas,
        ROUND(SUM(VS.qtd * VS.vrunt) * (V.perccomissao / 100.0), 2) AS comissao
    FROM TBVENDAS VS
    JOIN TBVENDEDOR V 
        ON VS.cdvdd = V.cdvdd
    WHERE LOWER(VS.status) = 'concluído'
    GROUP BY V.nmvdd, V.perccomissao
    ORDER BY comissao DESC;


E11:
    SELECT 
        VS.cdcli, 
        VS.nmcli,
        ROUND(SUM(VS.qtd * VS.vrunt), 2) AS gasto
    FROM TBVENDAS VS
    WHERE LOWER(VS.status) = 'concluído'
    GROUP BY VS.cdcli, VS.nmcli
    ORDER BY gasto DESC
    LIMIT 1;


E12:
    WITH VendedorMenorVenda AS (
        SELECT 
            VS.cdvdd,
            SUM(VS.qtd * VS.vrunt) AS valor_total_vendas
        FROM TBVENDAS VS
        WHERE LOWER(VS.status) = 'concluído'
        GROUP BY VS.cdvdd
        HAVING valor_total_vendas > 0
        ORDER BY valor_total_vendas ASC
        LIMIT 1
    )
    SELECT 
        D.cddep,
        D.nmdep,
        D.dtnasc,
        ROUND(VMV.valor_total_vendas, 2) AS valor_total_vendas
    FROM TBDEPENDENTE D
    JOIN VendedorMenorVenda VMV ON D.cdvdd = VMV.cdvdd;


E13:
    SELECT 
        VA.cdpro, 
        VA.nmcanalvendas, 
        VA.nmpro, 
        SUM(VA.qtd) AS quantidade_vendas
    FROM 
        TBVENDAS VA
    WHERE VA.status = 'Concluído' 
        AND (VA.nmcanalvendas = 'Ecommerce' OR VA.nmcanalvendas = 'Matriz')
    GROUP BY 
        VA.cdpro, VA.nmcanalvendas, VA.nmpro
    ORDER BY 
        quantidade_vendas ASC
    LIMIT 10;


E14:
    SELECT 
        v.estado,
        ROUND(AVG(qtd * vrunt), 2) AS gastomedio
    FROM 
        TBVENDAS v
    WHERE 
        v.status = 'Concluído' 
    GROUP BY 
        v.estado
    ORDER BY 
        gastomedio DESC;


E15:
    SELECT 
        cdven
    FROM 
        TBVENDAS
    WHERE 
        deletado = '1' 
    ORDER BY 
        cdven ASC;


E16:
    SELECT 
        estado,
        nmpro,
        ROUND(AVG(qtd), 4) AS quantidade_media
    FROM 
        TBVENDAS
    WHERE 
        status = 'Concluído'  
    GROUP BY 
        estado, nmpro
    ORDER BY 
        estado ASC, nmpro ASC;










