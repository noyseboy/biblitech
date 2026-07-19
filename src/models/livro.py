from dataclasses import dataclass


@dataclass
class Livro:
    isbn: str
    titulo: str
    editora: str
    ano_publicacao: int
    qtd_exemplares: int
    cnpj: str
