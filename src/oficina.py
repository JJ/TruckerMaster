from dataclasses import dataclass
from datetime import date

from camionero import Camionero
from disponibilidad import Disponibilidad
from viaje import Viaje

type ViajesPorFecha = dict[date, Viaje]


@dataclass
class Oficina:
    camioneros_por_identificador: dict[str, Camionero]
    viajes_por_camionero: dict[str, ViajesPorFecha]

    def puede_hacer(self, nombre: str) -> bool:
        camionero = self.camioneros_por_identificador[nombre]
        return camionero.disponibilidad is not Disponibilidad.NO_DISPONIBLE

    def asignar(self, nombre: str, fecha: date, viaje: Viaje) -> None:
        if not self.puede_hacer(nombre):
            raise ValueError("El camionero no puede hacer este viaje")
        viajes = self.viajes_por_camionero.setdefault(nombre, {})
        viajes[fecha] = viaje

    def repetiria_viaje_lejano(self, nombre: str, fecha: date, viaje: Viaje) -> bool:
        if not viaje.es_lejano():
            return False
        viajes = self.viajes_por_camionero.get(nombre, {})
        anterior = max((f for f in viajes if f < fecha), default=None)
        posterior = min((f for f in viajes if f > fecha), default=None)
        return any(
            viajes[f].es_lejano() for f in (anterior, posterior) if f is not None
        )
