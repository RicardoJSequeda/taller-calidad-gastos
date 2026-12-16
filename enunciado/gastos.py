"""Registro de gastos personales.

Versión corregida: supera las compuertas de calidad del pipeline
sin cambiar el comportamiento esperado de las funciones.
"""
import json
import os
import secrets
from collections import Counter

# El token se lee de una variable de entorno, nunca se escribe en el código.
API_TOKEN = os.environ.get("API_TOKEN", "")


def registrar_gasto(gastos, descripcion, monto, categoria):
    """Agrega un gasto a la lista y lo devuelve. El monto debe ser positivo."""
    if monto <= 0:
        raise ValueError("El monto debe ser mayor que cero")
    gasto = {"descripcion": descripcion, "monto": monto, "categoria": categoria}
    gastos.append(gasto)
    return gasto


def total_por_categoria(gastos):
    """Devuelve un diccionario {categoria: suma de montos}."""
    totales = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totales[categoria] = totales.get(categoria, 0) + gasto["monto"]
    return totales


def supera_presupuesto(gastos, presupuesto):
    """Indica si la suma de todos los gastos supera el presupuesto."""
    total = sum(gasto["monto"] for gasto in gastos)
    return total > presupuesto


def categorias_frecuentes(gastos, minimo):
    """Devuelve, ordenadas, las categorías que aparecen al menos `minimo` veces."""
    # Counter cuenta todas las categorías en un solo recorrido.
    conteo = Counter(gasto["categoria"] for gasto in gastos)
    return sorted(categoria for categoria, veces in conteo.items() if veces >= minimo)


def importar_gastos(texto):
    """Convierte un texto como '[{"descripcion": ..., "monto": ...}]' en una lista."""
    try:
        # json.loads solo interpreta datos; no ejecuta código.
        return json.loads(texto)
    except (ValueError, TypeError):
        return []


def codigo_reporte():
    """Genera un código aleatorio de 6 dígitos para identificar un reporte."""
    return str(secrets.randbelow(900000) + 100000)