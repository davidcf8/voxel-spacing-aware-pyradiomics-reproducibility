# Punto 6 — Continuidad

Se ejecutaron 179 razones distintas entre 1 y 8, incluyendo los valores solicitados, vecindades de todos los semienteros y vecinos representables por `nextafter`. Dos experimentos independientes: array fijo con metadatos variables y adquisición volumétrica del mismo objeto sinusoidal sin ruido. Incluye native, original y alternativa half-up para familias de replicación.

NumPy usa ties-to-even: rint(1.5)=2, rint(2.5)=2, rint(3.5)=4. Sus vecinos de punto flotante pueden caer a lados distintos. La alternativa floor(r+0.5) elige de manera diferente algunas mitades exactas, pero conserva escalones. Para ratios positivos, esta expresión también puede redondear prematuramente un nextafter por la suma flotante: se exporta el resultado real, no se presupone aritmética exacta.

La geometría representada es q*h y el error relativo (q*h-s)/s. Cerca de 1.5, el límite inferior es -1/3 y en el empate original el error es +1/3: error absoluto de hasta 33.333% en esa vecindad. Rounding no aproxima de forma continua la adquisición. En GLSZM las ocho características dependientes del tamaño cambian discretamente; GLRLM/GLDM incorporan cambios adicionales de vecindarios/runs.

La detección de isotropía usa allclose rtol=1e-8 y atol=1e-8; la tolerancia 1e-3 del helper de factores no evita el redondeo ni suaviza las características. La ruta original isotrópica vuelve al comportamiento estándar. Las rutas matemáticas experimentales isotrópicas se prueban separadamente en el punto5.

`continuity_features.csv` contiene todos los valores, geometría, extensiones y tiempos. `boundary_jumps.csv` conserva saltos entre muestras separadas por menos de 3e-6. La memoria de esta barrida es el máximo acumulado del proceso, no un pico aislado por caso; los picos aislados están en el punto9. El experimento de adquisición también incorpora cambios de forma, rasterización y discretización; no se atribuyen exclusivamente al algoritmo.
