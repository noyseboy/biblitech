from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Emprestimo:
    id_emprestimo: Optional[int]
    data_devolucao_real: Optional[date]
    status: str
    data_devolucao_prevista: date
    data_retirada: date
    cpf: str
    matricula: int
