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

    id_camionero = "CAM-01"

    oficina = Oficina(
        camioneros_por_identificador={id_camionero: camionero},
        viajes_por_camionero={id_camionero: {2026: [viaje]}},
    )

    assert oficina.camioneros_por_identificador[id_camionero] == camionero
    assert (
        oficina.camioneros_por_identificador[id_camionero].disponibilidad
        == Disponibilidad.DISPONIBLE_EN_TERMINAL
    )
    assert oficina.viajes_por_camionero[id_camionero][2026] == [viaje]
    assert (
        oficina.viajes_por_camionero[id_camionero][2026][0].destinatario.nombre
        == "Logística Sur S.L."
    )


def test_creacion_oficina_vacia() -> None:
    oficina = Oficina(
        camioneros_por_identificador={},
        viajes_por_camionero={},
    )

    assert oficina.camioneros_por_identificador == {}
    assert oficina.viajes_por_camionero == {}

    assert oficina.camioneros_por_identificador == {}
    assert oficina.viajes_por_camionero == {}
