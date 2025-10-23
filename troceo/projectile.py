# ---------------- projectile.py ----------------
from dataclasses import dataclass


@dataclass
class Projectile:
    """Modelo simple de un proyectil seguro (p. ej. pompóm de espuma).
    No contiene información peligrosa ni instrucciones físicas de construcción.
    """
    mass_kg: float
    name: str = "pompom_blando"


def __post_init__(self):
    if self.mass_kg <= 0:
        raise ValueError("La masa debe ser un número positivo")