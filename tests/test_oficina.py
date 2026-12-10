from dataclasses import replace
from datetime import date, timedelta

import pytest
from assertpy import assert_that

from camionero import Camionero
from destinatario import Destinatario
from disponibilidad import Disponibilidad
from oficina import Oficina
from preferencias import Preferencias
from viaje import DISTANCIA_LEJANA_KM, Viaje

NOMBRE = "Manolo"
FECHA = date(2026, 12, 3)
VIAJE = Viaje(
    identificador="VIAJE-100",
    distancia_km=320.5,
    rentabilidad_euros=450.0,
    mercancia_especial=False,
    destinatario=Destinatario(identificador="DEST-01", nombre="Logística Sur S.L."),
)
VIAJE_LEJANO = replace(
    VIAJE, identificador="VIAJE-200", distancia_km=DISTANCIA_LEJANA_KM + 1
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

    assert_that(oficina.viajes_por_camionero[NOMBRE]).is_equal_to({FECHA: VIAJE})


@pytest.mark.parametrize(
    ("disponibilidad", "viaje"),
    [(Disponibilidad.NO_DISPONIBLE, VIAJE)],
    ids=["camionero no disponible"],
)
def test_asignar_un_viaje_que_el_camionero_no_puede_hacer_da_error(
    disponibilidad: Disponibilidad, viaje: Viaje
) -> None:
    oficina = oficina_con_un_camionero(disponibilidad)

    assert_that(oficina.asignar).raises(ValueError).when_called_with(
        NOMBRE, FECHA, viaje
    ).contains("no puede hacer este viaje")
    assert_that(oficina.viajes_por_camionero).is_empty()


def oficina_con_viajes(viajes: dict[date, Viaje]) -> Oficina:
    oficina = oficina_con_un_camionero(Disponibilidad.DISPONIBLE_EN_TERMINAL)
    oficina.viajes_por_camionero[NOMBRE] = viajes
    return oficina


def test_viaje_lejano_tras_otro_lejano_se_repite() -> None:
    oficina = oficina_con_viajes({FECHA: VIAJE_LEJANO})

    repite = oficina.repetiria_viaje_lejano(
        NOMBRE, FECHA + timedelta(days=5), VIAJE_LEJANO
    )

    assert_that(repite).is_true()


def test_viaje_lejano_tras_uno_corto_no_se_repite() -> None:
    oficina = oficina_con_viajes({FECHA: VIAJE})

    repite = oficina.repetiria_viaje_lejano(
        NOMBRE, FECHA + timedelta(days=5), VIAJE_LEJANO
    )

    assert_that(repite).is_false()


def test_viaje_corto_tras_uno_lejano_no_se_repite() -> None:
    oficina = oficina_con_viajes({FECHA: VIAJE_LEJANO})

    repite = oficina.repetiria_viaje_lejano(NOMBRE, FECHA + timedelta(days=5), VIAJE)

    assert_that(repite).is_false()


def test_solo_cuenta_el_viaje_contiguo() -> None:
    oficina = oficina_con_viajes(
        {
            FECHA: VIAJE_LEJANO,
            FECHA + timedelta(days=3): VIAJE,
        }
    )

    repite = oficina.repetiria_viaje_lejano(
        NOMBRE, FECHA + timedelta(days=6), VIAJE_LEJANO
    )

    assert_that(repite).is_false()


def test_camionero_sin_viajes_no_repite_viaje_lejano() -> None:
    oficina = oficina_con_un_camionero(Disponibilidad.DISPONIBLE_EN_TERMINAL)

    repite = oficina.repetiria_viaje_lejano(NOMBRE, FECHA, VIAJE_LEJANO)

    assert_that(repite).is_false()


def test_viaje_lejano_antes_de_otro_lejano_se_repite() -> None:
    oficina = oficina_con_viajes({FECHA: VIAJE_LEJANO})

    repite = oficina.repetiria_viaje_lejano(
        NOMBRE, FECHA - timedelta(days=5), VIAJE_LEJANO
    )

    assert_that(repite).is_true()


def test_viaje_lejano_antes_de_uno_corto_no_se_repite() -> None:
    oficina = oficina_con_viajes({FECHA: VIAJE})

    repite = oficina.repetiria_viaje_lejano(
        NOMBRE, FECHA - timedelta(days=5), VIAJE_LEJANO
    )

    assert_that(repite).is_false()
