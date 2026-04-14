from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class Disciplina:
    id: int
    titulo: str
    data_inicio: date
    data_termino: date
    numero_vagas: int
    e_verao: bool