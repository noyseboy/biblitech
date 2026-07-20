-- ============================================================
-- BiblioTech - Sistema de Gestao de Biblioteca
-- Script de Criacao do Banco de Dados PostgreSQL
-- ============================================================

CREATE DATABASE biblitech;

\c biblitech;

-- -----------------------------------------------------------
-- Tabelas
-- -----------------------------------------------------------

CREATE TABLE usuario (
    cpf VARCHAR(11) PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    data_nascimento DATE NOT NULL,
    rua VARCHAR(100) NOT NULL,
    numero VARCHAR(10) NOT NULL,
    bairro VARCHAR(50) NOT NULL,
    cep VARCHAR(8) NOT NULL
);

CREATE TABLE telefone (
    cpf VARCHAR(11) NOT NULL,
    numero_telefone VARCHAR(15) NOT NULL,
    PRIMARY KEY (cpf, numero_telefone),
    FOREIGN KEY (cpf) REFERENCES usuario(cpf)
);

CREATE TABLE funcionario (
    matricula SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    salario DECIMAL(10,2) NOT NULL,
    cargo VARCHAR(50) NOT NULL
);

CREATE TABLE fornecedor (
    cnpj VARCHAR(14) PRIMARY KEY,
    razao_social VARCHAR(150) NOT NULL,
    email VARCHAR(100) NOT NULL
);

CREATE TABLE livro (
    isbn VARCHAR(13) PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    editora VARCHAR(100) NOT NULL,
    ano_publicacao INTEGER NOT NULL,
    qtd_exemplares INTEGER NOT NULL,
    cnpj VARCHAR(14) NOT NULL,
    FOREIGN KEY (cnpj) REFERENCES fornecedor(cnpj)
);

CREATE TABLE autor (
    isbn VARCHAR(13) NOT NULL,
    nome_autor VARCHAR(100) NOT NULL,
    PRIMARY KEY (isbn, nome_autor),
    FOREIGN KEY (isbn) REFERENCES livro(isbn)
);

CREATE TABLE categoria (
    isbn VARCHAR(13) NOT NULL,
    nome_categoria VARCHAR(50) NOT NULL,
    PRIMARY KEY (isbn, nome_categoria),
    FOREIGN KEY (isbn) REFERENCES livro(isbn)
);

CREATE TABLE emprestimo (
    id_emprestimo SERIAL PRIMARY KEY,
    data_devolucao_real DATE,
    status VARCHAR(20) NOT NULL DEFAULT 'ativo',
    data_devolucao_prevista DATE NOT NULL,
    data_retirada DATE NOT NULL,
    cpf VARCHAR(11) NOT NULL,
    matricula INTEGER NOT NULL,
    FOREIGN KEY (cpf) REFERENCES usuario(cpf),
    FOREIGN KEY (matricula) REFERENCES funcionario(matricula)
);

CREATE TABLE contem (
    id_emprestimo INTEGER NOT NULL,
    isbn VARCHAR(13) NOT NULL,
    qtd_emprestada INTEGER NOT NULL,
    PRIMARY KEY (id_emprestimo, isbn),
    FOREIGN KEY (id_emprestimo) REFERENCES emprestimo(id_emprestimo),
    FOREIGN KEY (isbn) REFERENCES livro(isbn)
);

CREATE TABLE multa (
    id_multa SERIAL PRIMARY KEY,
    valor DECIMAL(10,2) NOT NULL,
    status_pagamento VARCHAR(20) NOT NULL DEFAULT 'pendente',
    id_emprestimo INTEGER NOT NULL,
    FOREIGN KEY (id_emprestimo) REFERENCES emprestimo(id_emprestimo)
);