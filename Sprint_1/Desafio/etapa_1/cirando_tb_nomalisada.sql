-- Tabela Combustiveis
CREATE TABLE combustiveis (
    id_combustivel INT PRIMARY KEY,
    tipo_combustivel VARCHAR(50)
);

-- Tabela Clientes
CREATE TABLE clientes (
    id_cliente INT PRIMARY KEY,
    nome_cliente VARCHAR(100),
    cidade_cliente VARCHAR(100),
    estado_cliente VARCHAR(50),
    pais_cliente VARCHAR(50)
);

-- Tabela Vendedores
CREATE TABLE vendedores (
    id_vendedor INT PRIMARY KEY,
    nome_vendedor VARCHAR(100),
    sexo_vendedor SMALLINT,  -- 0 para masculino, 1 para feminino
    estado_vendedor VARCHAR(50)
);

-- Tabela Carros
CREATE TABLE carros (
    id_carro INT PRIMARY KEY,
    classi_carro VARCHAR(50),
    marca_carro VARCHAR(50),
    modelo_carro VARCHAR(50),
    ano_carro INT,
    id_combustivel INT,
    FOREIGN KEY (id_combustivel) REFERENCES Combustiveis(id_combustivel)
);

-- Tabela Locacoes
DROP TABLE locacoes;
CREATE TABLE locacoes (
    id_locacao INT PRIMARY KEY,
    id_cliente INT,
    id_carro INT,
    id_vendedor INT,
    data_locacao DATETIME,
    hora_locacao TIME,
    data_entrega_locacao DATE,
    hora_entrega_locacao TIME,
    qtd_diaria_locacao INT,
    vlr_diaria_locacao DECIMAL(10, 2),
    km_carro INT,
    FOREIGN KEY (id_cliente) REFERENCES Clientes(id_cliente),
    FOREIGN KEY (id_carro) REFERENCES Carros(id_carro),
    FOREIGN KEY (id_vendedor) REFERENCES Vendedores(id_vendedor)
);






