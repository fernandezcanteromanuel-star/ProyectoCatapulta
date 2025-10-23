
# ---------------- launcher.py ----------------
import math
from dataclasses import dataclass

@dataclass
class Launcher:
    """Abstracción de un lanzador educativo.
    - v0_nominal: velocidad teórica (m/s) antes de pérdidas.
    - efficiency: fracción (0,1] que modela pérdidas del mecanismo.
    """
    v0_nominal: float
    efficiency: float = 1.0

    def actual_speed(self) -> float:
        """Velocidad efectiva entregada al proyectil (m/s)."""
        if not (0 < self.efficiency <= 1.0):
            raise ValueError("efficiency debe estar en (0, 1]")
        if self.v0_nominal < 0:
            raise ValueError("v0_nominal debe ser no negativa")
        return self.v0_nominal * self.efficiency

    @staticmethod
    def ideal_range(v0: float, angle_deg: float, g: float = 9.81) -> float:
        """Rango ideal (sin rozamiento) para lanzamiento desde y hasta la misma altura.
        Fórmula: R = v0^2 * sin(2*theta) / g
        """
        theta = math.radians(angle_deg)
        return (v0 ** 2) * math.sin(2 * theta) / g

