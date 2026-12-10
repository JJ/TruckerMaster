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

    def puede_hacer(self, nombre: str, viaje: Viaje) -> bool:
        camionero = self.camioneros_por_identificador[nombre]
        return (
            camionero.disponibilidad is not Disponibilidad.NO_DISPONIBLE
            and camionero.preferencias.acepta_distancia(viaje.distancia_km)
            and camionero.preferencias.acepta_mercancia(viaje.mercancia_especial)
        )

    def asignar(self, nombre: str, fecha: date, viaje: Viaje) -> None:
        if not self.puede_hacer(nombre, viaje):
            raise ValueError("El camionero no puede hacer este viaje")
        viajes = self.viajes_por_camionero.setdefault(nombre, {})
        if fecha in viajes:
            raise ValueError("El camionero ya tiene un viaje ese día")
        viajes[fecha] = viaje

    def camioneros_que_pueden_hacer(self, fecha: date, viaje: Viaje) -> list[str]:
        return [
            nombre
            for nombre in self.camioneros_por_identificador
            if self.puede_hacer(nombre, viaje)
            and fecha not in self.viajes_por_camionero.get(nombre, {})
        ]
