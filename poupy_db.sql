/* Lógico_1: */

CREATE TABLE Dados_usuario (
    data_nasc DATE,
    nome VARCHAR
);

CREATE TABLE metas (
    nome VARCHAR,
    valor_alvo DOUBLE,
    id_meta INTEGER PRIMARY KEY AUTO_INCREMENT,
    data_alvo DATE
);

CREATE TABLE categoria (
    limite_mensal FLOAT,
    ativa ENUM,
    id_categoria INTEGER PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR,
    tipo ENUM("Receita", "Despesa"),
    natureza ENUM("Fixo", "Variavel","Extra")
);

CREATE TABLE lancamentos (
    data DATE,
    descricao VARCHAR,
    valor FLOAT,
    id_lancamento INTEGER PRIMARY KEY AUTO_INCREMENT,
    fk_metas_id_meta INTEGER,
    fk_categoria_id_categoria INTEGER,
    hora_lancamento TIMESTAMP
);
 
ALTER TABLE lancamentos ADD CONSTRAINT FK_lancamentos_2
    FOREIGN KEY (fk_metas_id_meta)
    REFERENCES metas (id_meta)
    ON DELETE SET NULL;
 
ALTER TABLE lancamentos ADD CONSTRAINT FK_lancamentos_3
    FOREIGN KEY (fk_categoria_id_categoria)
    REFERENCES categoria (id_categoria)
    ON DELETE CASCADE;
