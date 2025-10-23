from enum import Enum, auto

class Estado(Enum):
    PARADA = auto()
    MOVIMIENTO = auto()
    CARGADA = auto()
    DESCARGADA = auto()
