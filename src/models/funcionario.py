from dataclasses import dataclass


@dataclass
class Funcionario:
    matricula: str
    nome: str
    salario: float
    cargo: str
