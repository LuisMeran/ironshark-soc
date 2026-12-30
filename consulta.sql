-- Ventana móvil de cinco minutos antes de cada acceso correcto.
SELECT e.utc, e.cuenta, e.origen, COUNT(*) AS fallos
FROM eventos AS e
JOIN eventos AS f ON f.cuenta = e.cuenta AND f.origen = e.origen
 AND f.utc >= datetime(e.utc, '-5 minutes') AND f.utc < e.utc
WHERE e.resultado = 'exito' AND f.resultado = 'fallo'
GROUP BY e.utc, e.cuenta, e.origen
HAVING COUNT(*) >= 3
ORDER BY e.utc, e.cuenta, e.origen;
