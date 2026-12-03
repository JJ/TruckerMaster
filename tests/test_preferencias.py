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
