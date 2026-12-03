from dataclasses import dataclass

from disponibilidad import Disponibilidad
from preferencias import Preferencias


@dataclass(frozen=True)
class Camionero:
    preferencias: Preferencias
    disponibilidad: Disponibilidad
