from dataclasses import dataclass
from datetime import date

from camionero import Camionero
from viaje import Viaje

type ViajesPorFecha = dict[date, Viaje]


@dataclass
class Oficina:
    camioneros_por_identificador: dict[str, Camionero]
    viajes_por_camionero: dict[str, ViajesPorFecha]

    def asignar(self, nombre: str, fecha: date, viaje: Viaje) -> None:
        if not self.camioneros_por_identificador[nombre].puede_hacer(viaje):
            raise ValueError("El camionero no puede hacer este viaje")
        viajes = self.viajes_por_camionero.setdefault(nombre, {})
        if fecha in viajes:
            raise ValueError("El camionero ya tiene un viaje ese día")
        viajes[fecha] = viaje

