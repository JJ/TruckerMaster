from dataclasses import dataclass


@dataclass(frozen=True)
class Preferencias:
    distancia_max_km: float
    acepta_mercancia_especial: bool

    def acepta_distancia(self, distancia_km: float) -> bool:
        return distancia_km <= self.distancia_max_km
        