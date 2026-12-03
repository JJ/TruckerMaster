from dataclasses import replace
from datetime import date

import pytest

from camionero import Camionero
from destinatario import Destinatario
from disponibilidad import Disponibilidad
from oficina import Oficina
from preferencias import Preferencias
from viaje import Viaje

IDENTIFICADOR = "CAM-01"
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
        camioneros_por_identificador={IDENTIFICADOR: camionero},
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

    oficina.asignar(IDENTIFICADOR, FECHA, VIAJE)

    assert oficina.viajes_por_camionero[IDENTIFICADOR] == {FECHA: VIAJE}


@pytest.mark.parametrize(
    ("disponibilidad", "viaje", "motivo"),
    [
        (Disponibilidad.NO_DISPONIBLE, VIAJE, "no está disponible"),
        (
            Disponibilidad.DISPONIBLE_EN_TERMINAL,
            replace(VIAJE, distancia_km=600.0),
            "más largo",
        ),
        (
            Disponibilidad.DISPONIBLE_EN_TERMINAL,
            replace(VIAJE, mercancia_especial=True),
            "mercancía especial",
        ),
    ],
    ids=[
        "camionero no disponible",
        "viaje más largo de lo que acepta",
        "mercancía especial que no acepta",
    ],
)
def test_asignar_un_viaje_que_el_camionero_no_puede_hacer_da_error(
    disponibilidad: Disponibilidad, viaje: Viaje, motivo: str
) -> None:
    oficina = oficina_con_un_camionero(disponibilidad)

    with pytest.raises(ValueError, match=motivo):
        oficina.asignar(IDENTIFICADOR, FECHA, viaje)
    assert oficina.viajes_por_camionero == {}
