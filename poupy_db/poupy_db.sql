CREATE TABLE dados_usuario (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    data_nasc DATE NOT NULL,
    nome VARCHAR NOT NULL,
    saldo DOUBLE NOT NULL DEFAULT 0
);

CREATE TABLE metas (
    id_meta INTEGER PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    valor_alvo DOUBLE NOT NULL,
    data_alvo DATE NOT NULL,
    fk_dados_usuario_id INTEGER,
    FOREIGN KEY (fk_dados_usuario_id) REFERENCES dados_usuario (id) ON DELETE RESTRICT
);

CREATE TABLE categoria (
    id_categoria INTEGER PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    ativa BOOLEAN NOT NULL DEFAULT TRUE,
    tipo ENUM('receita', 'despesa', 'doacao', 'emprestimo') NOT NULL,
    natureza ENUM('fixo', 'variavel', 'extra') NOT NULL,
    fk_dados_usuario_id INTEGER,
    FOREIGN KEY (fk_dados_usuario_id) REFERENCES dados_usuario (id) ON DELETE CASCADE
);

CREATE TABLE lancamentos (
    id_lancamento INTEGER PRIMARY KEY AUTO_INCREMENT,
    criado_em DATE DEFAULT (CURRENT_DATE) NOT NULL, -- data será criado automaticamente
    descricao VARCHAR(200) NULL,
    valor DOUBLE NOT NULL,
    fk_metas_id_meta INTEGER,
    fk_categoria_id_categoria INTEGER,
    fk_dados_usuario_id INTEGER,
    FOREIGN KEY (fk_metas_id_meta) REFERENCES metas (id_meta) ON DELETE CASCADE,
    FOREIGN KEY (fk_categoria_id_categoria) REFERENCES categoria (id_categoria) ON DELETE RESTRICT,
    FOREIGN KEY (fk_dados_usuario_id) REFERENCES dados_usuario (id) ON DELETE CASCADE
);

INSERT INTO categoria -- Categorias (Padrão): Moradia, Alimentação, Transporte, Saúde, Lazer, Contas, Sonho, Outros 
VALUES
(DEFAULT,'Moradia','true','despesa','variavel',1),
(DEFAULT,'Alimentação','true','despesa','variavel',1),
(DEFAULT,'Transporte','true','despesa','variavel',1),
(DEFAULT,'Saúde','true','despesa','variavel',1),
(DEFAULT,'Lazer','true','despesa','variavel',1),
(DEFAULT,'Contas','true','despesa','variavel',1),
(DEFAULT,'Sonho','true','despesa','variavel',1),
(DEFAULT,'Outros','true','despesa','variavel',1),
(DEFAULT,'Salário','true','receita','fixo',1),
(DEFAULT,'Renda Extra','true','receita','extra',1);