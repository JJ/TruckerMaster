from datetime import date

from camionero import Camionero
from destinatario import Destinatario
from disponibilidad import Disponibilidad
from oficina import Oficina
from preferencias import Preferencias
from viaje import Viaje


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
