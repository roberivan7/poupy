CREATE TABLE dados_usuario (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    data_nasc DATE NOT NULL,
    nome VARCHAR NOT NULL,
    saldo DOUBLE NOT NULL DEFAULT 0
);

CREATE TABLE metas (
    id_meta INTEGER PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR,
    valor_alvo DOUBLE NOT NULL,
    data_alvo DATE,
    fk_Dados_usuario_id INTEGER
);

CREATE TABLE categoria (
    id_categoria INTEGER PRIMARY KEY AUTO_INCREMENT,
    limite_mensal FLOAT NOT NULL DEFAULT 0,
    ativa ENUM("true", "false") NOT NULL DEFAULT "true",
    nome VARCHAR NOT NULL,
    tipo ENUM("receita", "despesa","doacao","emprestimo") NOT NULL,
    natureza ENUM("fixo", "variavel","extra") NOT NULL,
    fk_Dados_usuario_id INTEGER
);

CREATE TABLE lancamentos (
    id_lancamento INTEGER PRIMARY KEY AUTO_INCREMENT,
    criado_em DATE DEFAULT (CURRENT_DATE) NOT NULL, -- data será criado automaticamente
    descricao VARCHAR NOT NULL,
    valor DOUBLE NOT NULL,
    fk_metas_id_meta INTEGER,
    fk_categoria_id_categoria INTEGER,
    fk_Dados_usuario_id INTEGER
);
 
ALTER TABLE metas ADD CONSTRAINT FK_metas_2
    FOREIGN KEY (fk_Dados_usuario_id)
    REFERENCES Dados_usuario (id)
    ON DELETE RESTRICT;
 
ALTER TABLE categoria ADD CONSTRAINT FK_categoria_2
    FOREIGN KEY (fk_Dados_usuario_id)
    REFERENCES Dados_usuario (id)
    ON DELETE CASCADE;
 
ALTER TABLE lancamentos ADD CONSTRAINT FK_lancamentos_2
    FOREIGN KEY (fk_metas_id_meta)
    REFERENCES metas (id_meta)
    ON DELETE CASCADE;
 
ALTER TABLE lancamentos ADD CONSTRAINT FK_lancamentos_3
    FOREIGN KEY (fk_categoria_id_categoria)
    REFERENCES categoria (id_categoria)
    ON DELETE RESTRICT;
 
ALTER TABLE lancamentos ADD CONSTRAINT FK_lancamentos_4
    FOREIGN KEY (fk_Dados_usuario_id)
    REFERENCES Dados_usuario (id)
    ON DELETE CASCADE;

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