# logica.py

ESTUDIANTES = {
    "123": "Gabriel Rodríguez",
    "456": "Elena Luna",
    "789": "Carlos Pérez",
    "101": "Ana García",
    "202": "Luis Morales"
}

ASIGNATURAS = [
    "Matemáticas",
    "Programación",
    "Bases de Datos",
    "Inteligencia Artificial"
]


def buscar_estudiante(documento):
    return ESTUDIANTES.get(documento)


def validar_nota(valor):
    try:
        valor = float(valor)
        return 0.0 <= valor <= 5.0
    except:
        return False


def validar_asistencia(valor):
    try:
        valor = float(valor)
        return 0 <= valor <= 100
    except:
        return False


def calcular_estado(notas, asistencia):

    promedio = sum(notas) / len(notas)

    if asistencia < 80:
        return promedio, "Reprobó por inasistencia", "red"

    if promedio >= 3.0:
        return promedio, "Aprobado", "green"

    return promedio, "Reprobó por nota", "red"
