CREATE DATABASE IF NOT EXISTS cadastro_clientes
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE cadastro_clientes;

CREATE TABLE IF NOT EXISTS clientes (
    id          INT UNSIGNED NOT NULL AUTO_INCREMENT,
    nome        VARCHAR(120) NOT NULL,
    telefone    VARCHAR(15)  NOT NULL,
    email       VARCHAR(120) NOT NULL,
    endereco    VARCHAR(255) NOT NULL,
    criado_em   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_clientes_email (email),
    KEY idx_clientes_nome (nome)
) ENGINE=InnoDB;
