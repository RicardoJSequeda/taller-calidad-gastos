"""Pruebas del registro de gastos."""
import time

import pytest

from gastos import (
    categorias_frecuentes,
    codigo_reporte,
    importar_gastos,
    registrar_gasto,
    supera_presupuesto,
    total_por_categoria,
)


def test_registrar_gasto_lo_agrega_a_la_lista():
    gastos = []
    registrar_gasto(gastos, "almuerzo", 18000, "comida")
    assert gastos == [{"descripcion": "almuerzo", "monto": 18000, "categoria": "comida"}]


def test_total_por_categoria_suma_por_separado():
    gastos = [
        {"descripcion": "almuerzo", "monto": 18000, "categoria": "comida"},
        {"descripcion": "bus", "monto": 3200, "categoria": "transporte"},
        {"descripcion": "cena", "monto": 25000, "categoria": "comida"},
    ]
    assert total_por_categoria(gastos) == {"comida": 43000, "transporte": 3200}


@pytest.mark.parametrize("monto", [0, -500])
def test_registrar_gasto_con_monto_no_positivo_lanza_error(monto):
    gastos = []
    with pytest.raises(ValueError):
        registrar_gasto(gastos, "almuerzo", monto, "comida")
    assert gastos == []


@pytest.mark.parametrize("presupuesto, esperado", [(10000, True), (50000, False)])
def test_supera_presupuesto(presupuesto, esperado):
    gastos = [{"descripcion": "almuerzo", "monto": 18000, "categoria": "comida"}]
    assert supera_presupuesto(gastos, presupuesto) is esperado


def test_categorias_frecuentes_devuelve_ordenadas_las_que_cumplen_el_minimo():
    gastos = [{"categoria": c} for c in ["transporte", "comida", "ocio", "comida", "transporte"]]
    assert categorias_frecuentes(gastos, 2) == ["comida", "transporte"]


def test_importar_gastos_con_json_valido():
    texto = '[{"descripcion": "bus", "monto": 3200}]'
    assert importar_gastos(texto) == [{"descripcion": "bus", "monto": 3200}]


def test_importar_gastos_con_texto_invalido_devuelve_lista_vacia():
    assert importar_gastos("esto no es JSON") == []


def test_codigo_reporte_tiene_seis_digitos():
    codigo = codigo_reporte()
    assert len(codigo) == 6 and codigo.isdigit()


@pytest.mark.rendimiento
def test_categorias_frecuentes_en_veinte_mil_gastos_es_rapido():
    # Arrange: 20 000 gastos repartidos en 2 000 categorías (10 de cada una).
    gastos = [{"descripcion": "g", "monto": 1000, "categoria": f"cat{i % 2000}"}
              for i in range(20_000)]
    # Act: medimos el tiempo.
    inicio = time.perf_counter()
    resultado = categorias_frecuentes(gastos, 10)
    duracion = time.perf_counter() - inicio
    # Assert: resultado correcto y en menos de medio segundo.
    assert len(resultado) == 2000
    assert duracion < 0.5, f"Tardó {duracion:.2f} s (límite: 0.5 s)"