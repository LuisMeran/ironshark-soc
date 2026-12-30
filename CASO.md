# Triaje de autenticaciones | Caso simulado

**Decisión inicial.** Revisar el acceso de lab01. La evidencia disponible no permite afirmar que la cuenta esté comprometida.

## Criterio

Por cada acceso correcto, contar los fallos de la misma cuenta y dirección IP en los cinco minutos anteriores. Se incluye el límite inicial y se excluye el instante del acceso. El umbral de tres fallos es ilustrativo.

## Resultado esperado

```text
2026-01-10 10:04:00 UTC | lab01 | 192.0.2.10 | 3 fallos previos
```

La cuenta lab01 registró fallos a las 10:00, 10:01 y 10:03 UTC. El acceso de las 10:04 cumple el criterio. El de las 10:10 queda fuera de la ventana y lab02 solo acumula un fallo.

## Investigación propuesta

1. Revisar si la cuenta suele conectarse desde ese dispositivo y en ese horario.
2. Contrastar los registros de autenticación multifactor con la actividad posterior al acceso.
3. Confirmar la actividad con el titular por un canal autorizado. Si la desconoce, escalar el caso con la cronología y los registros pertinentes.

**Limitaciones.** Un error de escritura repetido puede causar la misma señal. La consulta agrupa por dirección IP y no detecta intentos distribuidos entre varios orígenes. Los datos de ejemplo tienen una fila por evento y tiempos normalizados a UTC.

[Volver al portafolio](README.md)
