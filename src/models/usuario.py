from dataclasses import dataclass
from datetime import date


@dataclass
class Usuario:
    cpf: str
    nome: str
    data_nascimento: date
    rua: str
    numero: str
    bairro: str
    cep: str
