# ============================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programación
# Código del curso: 213022
# Grupo: 213022_644
# Estudiante: Valentina Rengifo Correa
# Actividad: Fase 5 - Evaluación Final POA
# Ejercicio seleccionado: Problema 5 - Horas trabajadas
# Autoría: Elaboración propia
# ============================================================

# Programa para calcular y clasificar las horas trabajadas


# Función para calcular y clasificar las horas semanales
def calcular_y_clasificar(recurso):
    """Calcula el total de horas semanales de un recurso y clasifica su jornada.

    Parámetros:
        recurso: lista con el nombre en la primera posición y las horas
                 de lunes a viernes en las siguientes.

    Retorna:
        El total de horas y la clasificación: "Sobretiempo" si el total
        es mayor a 40, o "Horario estándar" en caso contrario.
    """

    total_horas = 0

    # Recorrer las horas del recurso, sin incluir su nombre
    for horas in recurso[1:]:
        total_horas += horas

    # Clasificar la jornada según el total de horas
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


# Mensaje de bienvenida
print("Bienvenido al sistema de control de horas laborales")

# Crear una matriz vacía para almacenar los recursos
recursos = []

# Definir los días laborales
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

# Establecer la cantidad de recursos
cantidad_recursos = 4

# Registrar los recursos y sus horas trabajadas
for i in range(cantidad_recursos):

    print(f"\nRegistro del recurso {i + 1}")

    # Solicitar el nombre del recurso
    nombre = input("Ingrese el nombre del recurso: ")

    # Crear una fila con el nombre
    fila = [nombre]

    # Solicitar las horas trabajadas durante cada día
    for dia in dias:

        # Repetir la pregunta hasta que el dato sea válido
        while True:

            try:
                horas = float(input(f"Ingrese las horas trabajadas por {nombre} el día {dia}: "))

                if 0 <= horas <= 24:
                    break
                else:
                    print("Error: las horas deben estar entre 0 y 24.")

            except ValueError:
                print("Error: debe ingresar un valor numérico.")

        fila.append(horas)

    # Agregar el recurso completo a la matriz
    recursos.append(fila)

# Mostrar los resultados de cada recurso
print("\n--- RESUMEN SEMANAL ---")

for recurso in recursos:

    total_horas, clasificacion = calcular_y_clasificar(recurso)

    print(f"Recurso: {recurso[0]} | Total de horas: {total_horas} | Jornada: {clasificacion}")