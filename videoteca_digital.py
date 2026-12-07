"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 4: Videoteca digital

Programa que cuenta cuántos títulos del catálogo son populares (buena
calificación) y actuales (lanzados desde cierto año).
"""

# Matriz del catálogo: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
catalogo = [
    ["Sombras del Norte", 2022, 8.5, "Suspenso"],
    ["La Última Estación", 2019, 7.2, "Drama"],
    ["Risas en Cadena", 2023, 6.4, "Comedia"],
    ["Horizonte Rojo", 2021, 9.1, "Ciencia ficción"],
    ["El Viejo Faro", 2010, 8.8, "Drama"],
    ["Código Cero", 2024, 7.9, "Acción"],
    ["Camino a Casa", 2018, 5.5, "Aventura"],
    ["Noches de Neón", 2020, 8.0, "Romance"],
]

# Criterios (se pueden cambiar fácilmente)
CALIFICACION_MINIMA = 8
ANIO_LIMITE = 2020


def contar_titulos(matriz, calif_minima, anio_limite):
    """Cuenta los títulos que cumplen las DOS condiciones a la vez:
    calificación >= calif_minima y año >= anio_limite."""
    contador = 0

    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]

        if calificacion >= calif_minima and anio >= anio_limite:
            contador += 1

    return contador


# Programa principal
print("=" * 45)
print("   VIDEOTECA DIGITAL - TÍTULOS DESTACADOS")
print("=" * 45)
print(f"Criterios: calificación >= {CALIFICACION_MINIMA} y año >= {ANIO_LIMITE}")
print(f"Títulos en el catálogo: {len(catalogo)}")

total = contar_titulos(catalogo, CALIFICACION_MINIMA, ANIO_LIMITE)

print("-" * 45)
print(f"Títulos que cumplen ambos criterios: {total}")
