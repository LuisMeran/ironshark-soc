![IRONSHARK — Blue Team, SOC y seguridad de redes](IRONSHARK.png)

# Luis Enrique Meran Mora | Ciberseguridad defensiva

Estudio Ingeniería en Ciberseguridad en UNICARIBE y busco mi primera oportunidad como **analista SOC L1** en República Dominicana. Tengo más de tres años de experiencia en soporte TI, monitoreo de redes y protección de equipos.

[Contacto por LinkedIn](https://www.linkedin.com/in/luis-enrique-meran/) · Presencial e híbrido

## Laboratorio SIEM | Wazuh y Wireshark

¿Qué puedo observar desde un equipo y qué puedo comprobar en la red? En mi laboratorio trabajé con dos fuentes de información para investigar esa pregunta.

| Componente | Trabajo realizado |
| --- | --- |
| Windows Server 2019 | Configuré Active Directory para administrar el entorno. |
| Ubuntu Server | Implementé Wazuh Manager para centralizar registros y alertas. |
| Kali Linux y Wireshark | Realicé simulaciones controladas y analicé el tráfico de red para validar la telemetría. |

Para correlacionar una alerta con una captura, primero alinearía las zonas horarias y comprobaría qué equipos aparecen en ambas fuentes. Una conexión visible en la red por sí sola no confirma que la autenticación haya tenido éxito. Para eso revisaría el resultado registrado por el sistema.

## Ejercicio reproducible | Revisión de accesos con Python y SQL

[Leer el caso](CASO.md) · [Datos sintéticos](eventos.csv) · [Consulta SQL](consulta.sql) · [Ejecutar con Python](analisis.py)

El ejercicio identifica cuentas con varios fallos seguidos de un acceso correcto desde el mismo origen. Utiliza datos ficticios, independientes del laboratorio y de mis empleos anteriores.

Desde esta carpeta, ejecuta `python3 analisis.py` con Python 3.9 o superior. Solo utiliza la biblioteca estándar.
