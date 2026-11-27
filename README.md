# Control de horas laborales – Problema 5

**Universidad Nacional Abierta y a Distancia (UNAD)**
**Curso:** Fundamentos de Programación (213022) · **Grupo:** 213022_644
**Actividad:** Fase 5 – Evaluación Final POA
**Estudiante:** Valentina Rengifo Correa

## Descripción

Programa en Python que registra las horas trabajadas de lunes a viernes por 4 recursos de un equipo, calcula el total de horas semanales de cada uno y clasifica su jornada laboral.

## Lógica de negocio

| Total de horas semanales | Clasificación      |
|--------------------------|--------------------|
| Mayor a 40               | Sobretiempo        |
| 40 o menos               | Horario estándar   |

## Estructura del programa

- **Matriz de recursos:** lista de listas con el formato `[Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]`.
- **Función `calcular_y_clasificar(recurso)`:** suma las horas de la semana y retorna el total junto con la clasificación.
- **Estructuras repetitivas:** un ciclo `for` para registrar a los 4 recursos y sus 5 días, y un ciclo `while` para repetir la solicitud hasta que el dato sea válido.
- **Validación de datos:** solo acepta valores numéricos entre 0 y 24 horas por día (`try/except` y condicional).

## Requisitos

- Python 3.8 o superior

## Cómo ejecutarlo

```bash
python horas_trabajadas.py
```

El programa pedirá el nombre de cada recurso y las horas trabajadas cada día.

## Ejemplo de salida

```
--- RESUMEN SEMANAL ---
Recurso: Ana | Total de horas: 40.0 | Jornada: Horario estándar
Recurso: Luis | Total de horas: 44.0 | Jornada: Sobretiempo
```

## Archivos

- `horas_trabajadas.py`: código fuente de la solución.
