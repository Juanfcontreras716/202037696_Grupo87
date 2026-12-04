"""Filtrado de ruido térmico en calderas industriales."""
import timeit

TEMPERATURAS_CALDERA = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000


def filtrar_ruido_termico() -> list[float]:
    """Calcula el promedio móvil acumulado de las temperaturas."""
    temperaturas_filtradas = []
    suma_acumulada = 0.0

    for indice, temperatura in enumerate(TEMPERATURAS_CALDERA, start=1):
        suma_acumulada += temperatura
        temperaturas_filtradas.append(suma_acumulada / indice)

    return temperaturas_filtradas


if __name__ == "__main__":
    segundos = timeit.timeit(filtrar_ruido_termico, number=100) / 100
    print(f"Tiempo promedio: {segundos * 1000:.3f} ms")
