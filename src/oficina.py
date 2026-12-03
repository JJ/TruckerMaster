from dataclasses import dataclass

from camionero import Camionero
from viaje import Viaje

type ViajesPorMes = dict[int, list[Viaje]]


@dataclass
class Oficina:
    camioneros_por_identificador: dict[str, Camionero]
    viajes_por_camionero: dict[str, ViajesPorMes]
