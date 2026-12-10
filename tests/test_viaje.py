import pytest

from destinatario import Destinatario
from viaje import DISTANCIA_LEJANA_KM, Viaje


def viaje_de(distancia_km: float) -> Viaje:
    return Viaje(
        identificador="VIAJE-100",
        distancia_km=distancia_km,
        rentabilidad_euros=450.0,
        mercancia_especial=False,
        destinatario=Destinatario(identificador="DEST-01", nombre="Logística Sur S.L."),
    )


@pytest.mark.parametrize(
    ("distancia_km", "esperado"),
    [
        (320.5, False),
        (DISTANCIA_LEJANA_KM, False),
        (DISTANCIA_LEJANA_KM + 0.1, True),
        (2500.0, True),
    ],
    ids=[
        "viaje corto",
        "justo en el umbral",
        "justo por encima del umbral",
        "viaje muy largo",
    ],
)
def test_es_lejano_si_supera_el_umbral(distancia_km: float, esperado: bool) -> None:
    assert viaje_de(distancia_km).es_lejano() is esperado
