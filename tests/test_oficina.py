from dataclasses import replace
from datetime import date

import pytest

from camionero import Camionero
from destinatario import Destinatario
from disponibilidad import Disponibilidad
from oficina import Oficina
from preferencias import Preferencias
from viaje import Viaje

NOMBRE = "Manolo"
FECHA = date(2026, 12, 3)
VIAJE = Viaje(
    identificador="VIAJE-100",
    distancia_km=320.5,
    rentabilidad_euros=450.0,
    mercancia_especial=False,
    destinatario=Destinatario(identificador="DEST-01", nombre="Logística Sur S.L."),
)


def oficina_con_un_camionero(disponibilidad: Disponibilidad) -> Oficina:
    camionero = Camionero(
        preferencias=Preferencias(
            distancia_max_km=500.0,
            acepta_mercancia_especial=False,
        ),
        disponibilidad=disponibilidad,
    )
    return Oficina(
        camioneros_por_identificador={NOMBRE: camionero},
        viajes_por_camionero={},
    )


def test_creacion_oficina_con_camioneros_y_viajes() -> None:
    preferencias = Preferencias(
        distancia_max_km=500.0,
        acepta_mercancia_especial=True,
    )
    camionero = Camionero(
        preferencias=preferencias,
        disponibilidad=Disponibilidad.DISPONIBLE_EN_TERMINAL,
    )

    destinatario = Destinatario(
        identificador="DEST-01",
        nombre="Logística Sur S.L.",
    )
    viaje = Viaje(
        identificador="VIAJE-100",
        distancia_km=320.5,
        rentabilidad_euros=450.0,
        mercancia_especial=False,
        destinatario=destinatario,
    )

    nombre_camionero = "Manolo"
    fecha = date(2026, 12, 3)

    oficina = Oficina(
        camioneros_por_identificador={nombre_camionero: camionero},
        viajes_por_camionero={nombre_camionero: {fecha: viaje}},
    )

    assert oficina.camioneros_por_identificador[nombre_camionero] == camionero
    assert oficina.viajes_por_camionero[nombre_camionero][fecha] == viaje


def test_creacion_oficina_vacia() -> None:
    oficina = Oficina(
        camioneros_por_identificador={},
        viajes_por_camionero={},
    )

    assert oficina.camioneros_por_identificador == {}
    assert oficina.viajes_por_camionero == {}


def test_asignar_guarda_el_viaje_en_su_fecha() -> None:
    oficina = oficina_con_un_camionero(Disponibilidad.DISPONIBLE_EN_TERMINAL)

    oficina.asignar(NOMBRE, FECHA, VIAJE)

    assert oficina.viajes_por_camionero[NOMBRE] == {FECHA: VIAJE}


@pytest.mark.parametrize(
    ("disponibilidad", "viaje"),
    [
        (Disponibilidad.NO_DISPONIBLE, VIAJE),
        (Disponibilidad.DISPONIBLE_EN_TERMINAL, replace(VIAJE, distancia_km=600.0)),
        (
            Disponibilidad.DISPONIBLE_EN_TERMINAL,
            replace(VIAJE, mercancia_especial=True),
        ),
    ],
    ids=[
        "camionero no disponible",
        "viaje más largo de lo que acepta",
        "mercancía especial que no acepta",
    ],
)
def test_asignar_un_viaje_que_el_camionero_no_puede_hacer_da_error(
    disponibilidad: Disponibilidad, viaje: Viaje
) -> None:
    oficina = oficina_con_un_camionero(disponibilidad)

    with pytest.raises(ValueError, match="no puede hacer este viaje"):
        oficina.asignar(NOMBRE, FECHA, viaje)
    assert oficina.viajes_por_camionero == {}


def test_asignar_un_segundo_viaje_el_mismo_dia_da_error() -> None:
    oficina = oficina_con_un_camionero(Disponibilidad.DISPONIBLE_EN_TERMINAL)
    oficina.asignar(NOMBRE, FECHA, VIAJE)

    with pytest.raises(ValueError, match="ya tiene un viaje ese día"):
        oficina.asignar(NOMBRE, FECHA, replace(VIAJE, identificador="VIAJE-101"))
    assert oficina.viajes_por_camionero[NOMBRE] == {FECHA: VIAJE}


def test_camioneros_que_pueden_hacer_un_viaje_ese_dia() -> None:
    oficina = oficina_con_un_camionero(Disponibilidad.DISPONIBLE_EN_TERMINAL)
    manolo = oficina.camioneros_por_identificador[NOMBRE]
    oficina.camioneros_por_identificador["Pepe"] = replace(
        manolo, disponibilidad=Disponibilidad.NO_DISPONIBLE
    )
    oficina.camioneros_por_identificador["Lola"] = manolo
    oficina.asignar("Lola", FECHA, VIAJE)

    assert oficina.camioneros_que_pueden_hacer(FECHA, VIAJE) == [NOMBRE]
