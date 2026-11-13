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
    tipo ENUM("receita", "despesa"),
    natureza ENUM("fixo", "variavel","extra")
);

INSERT INTO categoria -- Categorias (Padrão): Moradia, Alimentação, Transporte, Saúde, Lazer, Contas, Sonho, Outros 
VALUES
(DEFAULT,'Moradia','true','despesa','variavel'),
(DEFAULT,'Alimentação','true','despesa','variavel'),
(DEFAULT,'Transporte','true','despesa','variavel'),
(DEFAULT,'Saúde','true','despesa','variavel'),
(DEFAULT,'Lazer','true','despesa','variavel'),
(DEFAULT,'Contas','true','despesa','variavel'),
(DEFAULT,'Sonho','true','despesa','variavel'),
(DEFAULT,'Outros','true','despesa','variavel'),
(DEFAULT,'Salário','true','receita','fixo'),
(DEFAULT,'Renda Extra','true','receita','extra');

CREATE TABLE lancamentos (
    data DATE,
    descricao VARCHAR,
    valor FLOAT,
    id_lancamento INTEGER PRIMARY KEY AUTO_INCREMENT,
    fk_metas_id_meta INTEGER,
    fk_categoria_id_categoria INTEGER,
    hora_lancamento TEXT DEFAULT current_TIMESTAMP
);
 
ALTER TABLE lancamentos ADD CONSTRAINT FK_lancamentos_2
    FOREIGN KEY (fk_metas_id_meta)
    REFERENCES metas (id_meta)
    ON DELETE SET NULL;
 
ALTER TABLE lancamentos ADD CONSTRAINT FK_lancamentos_3
    FOREIGN KEY (fk_categoria_id_categoria)
    REFERENCES categoria (id_categoria)
    ON DELETE RESTRICT;

