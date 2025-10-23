from dataclasses import dataclass

@dataclass
class Municion:
    """Representa una munición segura/abstracta para la simulación."""
    nombre: str
    masa_kg: float
    descripcion: str = ""

    def __post_init__(self):
        if self.masa_kg <= 0:
            raise ValueError("La masa debe ser un número positivo")

    def __repr__(self):
        return f"{self.nombre} ({self.masa_kg} kg)"
