/* Lógico_1: */

CREATE TABLE Dados_usuario (
    data_nasc DATE NOT NULL,
    nome VARCHAR NOT NULL,
    saldo DOUBLE NOT NULL DEFAULT 0;
);

CREATE TABLE metas (
    nome VARCHAR NOT NULL,
    valor_alvo DOUBLE NOT NULL,
    id_meta INTEGER PRIMARY KEY AUTO_INCREMENT,
    data_alvo DATE NOT NULL
);

CREATE TABLE categoria (
    limite_mensal FLOAT NOT NULL DEFAULT 0,
    ativa ENUM("true", "false") NOT NULL DEFAULT "true",
    id_categoria INTEGER PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR NOT NULL,
    tipo ENUM("receita", "despesa","doacao","emprestimo") NOT NULL,
    natureza ENUM("fixo", "variavel","extra") NOT NULL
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
    data DATE NOT NULL,
    descricao VARCHAR NOT NULL,
    valor FLOAT NOT NULL,
    id_lancamento INTEGER PRIMARY KEY AUTO_INCREMENT,
    fk_metas_id_meta INTEGER NOT NULL,
    fk_categoria_id_categoria INTEGER NOT NULL,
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

