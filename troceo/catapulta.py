from dataclasses import dataclass, field
import math
import random
from typing import List, Optional

from municion import Municion
from estado import Estado

@dataclass
class Catapulta:
    """Clase que modela una catapulta educativa de forma abstracta."""
    peso_kg: float
    potencia: float
    municiones: List[Municion] = field(default_factory=list)
    estado: Estado = Estado.PARADA
    cargada_con: Optional[Municion] = None

    eficiencia_base: float = 0.8
    ruido_experimental: float = 0.05

    def agregar_municion(self, m: Municion):
        self.municiones.append(m)

    def cargar(self, indice: int = 0) -> str:
        if self.estado == Estado.MOVIMIENTO:
            raise RuntimeError("No se puede cargar mientras la catapulta está en movimiento")
        if not self.municiones:
            raise RuntimeError("No hay munición disponible")
        if indice < 0 or indice >= len(self.municiones):
            raise IndexError("Índice de munición fuera de rango")
        self.cargada_con = self.municiones.pop(indice)
        self.estado = Estado.CARGADA
        return f"Cargada con {self.cargada_con}"

    def descargar(self) -> str:
        if self.cargada_con is None:
            return "No había munición cargada"
        self.municiones.append(self.cargada_con)
        self.cargada_con = None
        self.estado = Estado.DESCARGADA
        return "Munición descargada"

    def poner_en_movimiento(self) -> str:
        if self.estado == Estado.MOVIMIENTO:
            return "Ya está en movimiento"
        self.estado = Estado.MOVIMIENTO
        return "Catapulta en movimiento"

    def parar(self) -> str:
        self.estado = Estado.PARADA
        return "Catapulta parada"

    def _calcular_velocidad_inicial(self) -> float:
        eficiencia = max(0.1, self.eficiencia_base * (1.0 - 0.08 * (self.peso_kg - 1.0)))
        v0 = math.sqrt(max(0.0, self.potencia)) * eficiencia
        v0 *= random.uniform(1 - self.ruido_experimental, 1 + self.ruido_experimental)
        return float(v0)

    def estimar_alcance(self, angulo_deg: float = 45.0) -> float:
        if self.cargada_con is None:
            return 0.0
        g = 9.81
        v0 = self._calcular_velocidad_inicial()
        theta = math.radians(angulo_deg)
        R = (v0 ** 2) * math.sin(2 * theta) / g
        masa = self.cargada_con.masa_kg
        penalty = 1.0 - min(0.5, 0.1 * masa)
        R *= penalty
        return max(0.0, R)

    def disparar(self, angulo_deg: float = 45.0) -> dict:
        if self.cargada_con is None:
            return {"exito": False, "mensaje": "No hay munición cargada.", "alcance_m": 0.0}
        self.poner_en_movimiento()
        alcance = self.estimar_alcance(angulo_deg)
        disparada = self.cargada_con
        self.cargada_con = None
        self.estado = Estado.DESCARGADA
        return {
            "exito": True,
            "municion": disparada.nombre,
            "alcance_m": round(alcance, 3),
            "angulo_deg": angulo_deg
        }
