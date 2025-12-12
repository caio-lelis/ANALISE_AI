DROP TABLE IF EXISTS relatorio , usuario_politico , usuario_geral , usuario_admin CASCADE;

-- Tabela de usuários administradores
CREATE TABLE usuario_admin (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    senha VARCHAR(200) NOT NULL,
    is_admin BOOLEAN DEFAULT TRUE
);

-- Tabela de usuários gerais (agências)
CREATE TABLE usuario_geral (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf  VARCHAR(14) UNIQUE NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    senha VARCHAR(200) NOT NULL,
    qntd_mencoes_disp INT DEFAULT 0,
    qntd_mencoes_total INT DEFAULT 0
);

-- Tabela de políticos cadastrados
CREATE TABLE usuario_politico (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cargo VARCHAR(100),
    usr_face VARCHAR(150),
    usr_insta VARCHAR(150),
    usr_twitter VARCHAR(150),
    usr_tiktok VARCHAR(150),
    usuario_geral_id INT NOT NULL,
    FOREIGN KEY (usuario_geral_id) REFERENCES usuario_geral(id) ON DELETE CASCADE
);

-- Tabela de relatórios
CREATE TABLE relatorio (
    id SERIAL PRIMARY KEY,
    dat_relatorio DATE NOT NULL,
    usuario_politico_id INT NOT NULL,
    total_mencoes_face INT DEFAULT 0,
    total_mencoes_insta INT DEFAULT 0,
    total_mencoes_twitter INT DEFAULT 0,
    total_mencoes_tiktok INT DEFAULT 0,
    mencoes_positivas_face INT DEFAULT 0,
    mencoes_positivas_insta INT DEFAULT 0,
    mencoes_positivas_twitter INT DEFAULT 0,
    mencoes_positivas_tiktok INT DEFAULT 0,
    mencoes_negativas_face INT DEFAULT 0,
    mencoes_negativas_insta INT DEFAULT 0,
    mencoes_negativas_twitter INT DEFAULT 0,
    mencoes_negativas_tiktok INT DEFAULT 0,
    mencoes_neutras_face INT DEFAULT 0,
    mencoes_neutras_insta INT DEFAULT 0,
    mencoes_neutras_twitter INT DEFAULT 0,
    mencoes_neutras_tiktok INT DEFAULT 0,
    analise_completa TEXT,
    feedback_analise TEXT,
    FOREIGN KEY (usuario_politico_id) REFERENCES usuario_politico(id) ON DELETE CASCADE
);
