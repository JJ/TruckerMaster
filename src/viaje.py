from dataclasses import dataclass

from destinatario import Destinatario

DISTANCIA_LEJANA_KM = 700.0


@dataclass(frozen=True)
class Viaje:
    identificador: str
    distancia_km: float
    rentabilidad_euros: float
    mercancia_especial: bool
    destinatario: Destinatario

    def es_lejano(self) -> bool:
        return self.distancia_km > DISTANCIA_LEJANA_KM
