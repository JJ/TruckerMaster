from dataclasses import dataclass
from datetime import date

from camionero import Camionero
from viaje import Viaje

type ViajesPorFecha = dict[date, Viaje]


@dataclass
class Oficina:
    camioneros_por_identificador: dict[str, Camionero]
    viajes_por_camionero: dict[str, ViajesPorFecha]

    def asignar(self, identificador: str, fecha: date, viaje: Viaje) -> None:
        if not self.camioneros_por_identificador[identificador].puede_hacer(viaje):
            raise ValueError("El camionero no puede hacer este viaje")
        viajes = self.viajes_por_camionero.setdefault(identificador, {})
        viajes[fecha] = viaje

