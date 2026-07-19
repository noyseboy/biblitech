from dataclasses import dataclass
from typing import Optional


@dataclass
class Multa:
    id_multa: Optional[int]
    valor: float
    status_pagamento: str
    id_emprestimo: int
