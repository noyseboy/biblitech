from dataclasses import dataclass


@dataclass
class Fornecedor:
    cnpj: str
    razao_social: str
    email: str
