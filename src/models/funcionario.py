from dataclasses import dataclass


@dataclass
class Funcionario:
    matricula: int
    nome: str
    salario: float
    cargo: str
