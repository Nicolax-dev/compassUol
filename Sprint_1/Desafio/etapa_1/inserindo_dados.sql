select * from tb_locacao;
select * from carros;
select * from clientes;
select * from combustiveis ;
select * from locacoes;
select * from vendedores;


INSERT INTO clientes (id_cliente, nome_cliente, cidade_cliente, estado_cliente, pais_cliente)
SELECT DISTINCT idCliente, nomeCliente, cidadeCliente, estadoCliente, paisCliente
FROM tb_locacao;

select * from clientes c  ;
-----------------------------------------------------------------------------------------------------------


INSERT INTO combustiveis (id_combustivel, tipo_combustivel)
SELECT DISTINCT idCombustivel, tipoCombustivel
FROM tb_locacao;

select * from combustiveis c   ;
-----------------------------------------------------------------------------------------------------------

INSERT INTO vendedores (id_vendedor, nome_vendedor, sexo_vendedor, estado_vendedor)
SELECT DISTINCT idVendedor, nomeVendedor, sexoVendedor, estadoVendedor
FROM tb_locacao;

select * from vendedores v ;
-----------------------------------------------------------------------------------------------------------

INSERT INTO carros (id_carro, classi_carro, marca_carro, modelo_carro, ano_carro, id_combustivel)
SELECT DISTINCT 
    idCarro, 
    classiCarro, 
    marcaCarro, 
    modeloCarro, 
    anoCarro,
    idCombustivel
FROM tb_locacao;

select * from carros c  ;

-----------------------------------------------------------------------------------------------------------


INSERT INTO locacoes (
    id_locacao, 
    id_cliente, 
    id_carro, 
    id_vendedor, 
    data_locacao, 
    hora_locacao, 
    data_entrega_locacao, 
    hora_entrega_locacao, 
    qtd_diaria_locacao, 
    vlr_diaria_locacao, 
    km_carro
)
SELECT 
    idLocacao, 
    (SELECT id_cliente FROM clientes WHERE clientes.id_cliente = tb_locacao.idCliente) AS id_cliente,
    (SELECT id_carro FROM carros WHERE carros.id_carro = tb_locacao.idCarro) AS id_carro,
    (SELECT id_vendedor FROM vendedores WHERE vendedores.id_vendedor = tb_locacao.idVendedor) AS id_vendedor,
    -- Transformação da data de locação
    SUBSTR(dataLocacao, 1, 4) || '-' || 
    SUBSTR(dataLocacao, 5, 2) || '-' || 
    SUBSTR(dataLocacao, 7, 2) AS data_locacao,  
    horaLocacao, 
    -- Transformação da data de entrega
    SUBSTR(dataEntrega, 1, 4) || '-' || 
    SUBSTR(dataEntrega, 5, 2) || '-' || 
    SUBSTR(dataEntrega, 7, 2) AS data_entrega_locacao,  
    horaEntrega, 
    qtdDiaria, 
    vlrDiaria, 
    kmCarro
FROM tb_locacao;


select * from locacoes l   ;
select * from tb_locacao   ;




