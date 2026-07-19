from dataclasses import dataclass


@dataclass
class Contem:
    id_emprestimo: int
    isbn: str
    qtd_emprestada: int
