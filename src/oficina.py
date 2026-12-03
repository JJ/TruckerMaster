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

    def asignar(self, identificador: str, fecha: date, viaje: Viaje) -> None:
        camionero = self.camioneros_por_identificador[identificador]
        if camionero.disponibilidad == Disponibilidad.NO_DISPONIBLE:
            raise ValueError("El camionero no está disponible")
        if not camionero.preferencias.acepta_distancia(viaje.distancia_km):
            raise ValueError("El viaje es más largo de lo que acepta el camionero")
        if not camionero.preferencias.acepta_mercancia(viaje.mercancia_especial):
            raise ValueError("El camionero no acepta mercancía especial")
        viajes = self.viajes_por_camionero.setdefault(identificador, {})
        viajes[fecha] = viaje

