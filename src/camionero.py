from dataclasses import dataclass

from disponibilidad import Disponibilidad
from preferencias import Preferencias
from viaje import Viaje


@dataclass
class Camionero:
    preferencias: Preferencias
    disponibilidad: Disponibilidad

    def puede_hacer(self, viaje: Viaje) -> bool:
        return (
            self.disponibilidad is not Disponibilidad.NO_DISPONIBLE
            and self.preferencias.acepta_distancia(viaje.distancia_km)
            and self.preferencias.acepta_mercancia(viaje.mercancia_especial)
        )
