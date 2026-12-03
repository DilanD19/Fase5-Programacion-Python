
# Universidad Nacional Abierta y a Distancia - UNAD
# Estudiante: Dilan Andrés Duarte Marta
# Grupo: 213022_1037
# Fase 5 - Fundamentos de Programación
# Problema 5: Clasificación de la jornada laboral

# Matriz de recursos y horas trabajadas
recursos = [
    ["Carlos", 8, 8, 9, 8, 10],
    ["María", 8, 8, 8, 8, 8],
    ["Andrés", 7, 8, 7, 8, 7],
    ["Laura", 9, 9, 8, 9, 8]
]

# Función para calcular y clasificar la jornada
def calcular_jornada(recurso):
    total_horas = 0

    # Sumar las horas de lunes a viernes
    for dia in range(1, 6):
        total_horas += recurso[dia]

    # Clasificar la jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


# Mostrar los resultados
print("=" * 55)
print("REPORTE SEMANAL DE HORAS TRABAJADAS")
print("=" * 55)

# Recorrer la matriz de recursos
for recurso in recursos:
    nombre = recurso[0]
    total, jornada = calcular_jornada(recurso)

    print("Nombre del recurso:", nombre)
    print("Total de horas semanales:", total)
    print("Clasificación:", jornada)
    print("-" * 55)
