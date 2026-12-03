import pytest

from preferencias import Preferencias


def test_acepta_viaje_mas_corto_que_su_maximo() -> None:
    preferencias = Preferencias(distancia_max_km=500, acepta_mercancia_especial=False)
    assert preferencias.acepta_distancia(300)


def test_acepta_viaje_igual_a_su_maximo() -> None:
    preferencias = Preferencias(distancia_max_km=500, acepta_mercancia_especial=False)
    assert preferencias.acepta_distancia(500)


def test_rechaza_viaje_mas_largo_que_su_maximo() -> None:
    preferencias = Preferencias(distancia_max_km=500, acepta_mercancia_especial=False)
    assert not preferencias.acepta_distancia(2000)


@pytest.mark.parametrize(
    ("acepta_mercancia_especial", "mercancia_especial", "acepta"),
    [(True, True, True), (False, True, False), (False, False, True)],
    ids=["la acepta", "no la acepta", "viaje sin mercancía especial"],
)
def test_acepta_mercancia_especial_solo_si_quiere(
    acepta_mercancia_especial: bool, mercancia_especial: bool, acepta: bool
) -> None:
    preferencias = Preferencias(
        distancia_max_km=500, acepta_mercancia_especial=acepta_mercancia_especial
    )
    assert preferencias.acepta_mercancia(mercancia_especial) == acepta
