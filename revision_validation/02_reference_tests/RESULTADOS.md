# Punto 2 — Referencia matemática independiente

`src/reference_numpy.py` usa NumPy, itertools y Counter; no importa PyRadiomics ni módulos C. Enumera pares, líneas, componentes conectados y vecindarios explícitamente. Las fórmulas se contrastan con las definiciones de la versión upstream fijada, usando casos pequeños aptos para inspección manual.

Once casos: constante, vóxel único, dos adyacentes, dos desconectados, 2x2x3, damero, bandas, gradiente, diagonal, zonas desconectadas e irregular. Cinco configuraciones por caso incluyen isotropía con opción activa e inactiva, anisotropía axial y multiaxial, distancias [1,2] y alpha=1. Resultado: **4125/4125 comparaciones de las 75 características** pasan (rtol=1e-8, atol=1e-10). Las matrices nativas por dirección/familia también coinciden; CSV completos incluidos. Las 660 comparaciones adicionales de NGTDM vectorizado experimental con el bucle independiente pasan.

Se detectó un error en la primera referencia MCC: eliminaba niveles vacíos por dirección, mientras el backend conserva los niveles globales de la ROI. Se corrigió únicamente la referencia; tablas iniciales y logs permanecen. La implementación original no se modificó para obtener concordancia.

## Convenciones degeneradas

Una ROI sin pares válidos deja indefinidas muchas características GLCM/GLRLM; se conservan NaN. MCC devuelve 1 para una ROI con un solo nivel global, incluso sin pares. NGTDM incluye un vóxel sin vecinos en n_i y asigna diferencia cero: coarseness=1e6 cuando su denominador es cero; strength y busyness=0 en sus casos degenerados. Estas son convenciones de software, no mediciones informativas de textura. Direcciones GLRLM sin ninguna línea con más de un vóxel de ROI se descartan conforme al backend. Las fixtures incluyen explícitamente estos casos.

## Ejemplos manuales

Dos zonas: nivel 1 con tamaño 2 y nivel 2 con tamaño 1. N_z=2, N_v=3. La distribución conjunta tiene probabilidades 1/2 y 1/2. Las 16 expectativas, assertadas en pytest, son:

| Feature GLSZM | Esperado |
|---|---:|
| SmallAreaEmphasis | 0.625 |
| LargeAreaEmphasis | 2.5 |
| GrayLevelNonUniformity | 1 |
| GrayLevelNonUniformityNormalized | 0.5 |
| SizeZoneNonUniformity | 1 |
| SizeZoneNonUniformityNormalized | 0.5 |
| ZonePercentage | 2/3 |
| GrayLevelVariance | 0.25 |
| ZoneVariance | 0.25 |
| ZoneEntropy | 1 |
| LowGrayLevelZoneEmphasis | 0.625 |
| HighGrayLevelZoneEmphasis | 2.5 |
| SmallAreaLowGrayLevelEmphasis | 0.25 |
| SmallAreaHighGrayLevelEmphasis | 2.125 |
| LargeAreaLowGrayLevelEmphasis | 2.125 |
| LargeAreaHighGrayLevelEmphasis | 4 |

Dos niveles adyacentes 1 y 2: GLCM simétrica con p12=p21=1/2; contrast=1, correlation=-1, joint entropy=1 y MCC=1. En NGTDM n=(1,1), s=(1,1): coarseness=1, contrast=0.25, busyness=1, complexity=1 y strength=1.

`tests/test_reference.py` contiene aserciones de valores esperados y verificaciones sobre tablas ejecutadas. `src/run_tests.py` ejecuta la suite y genera JUnit. No se afirma conformidad IBSI para variantes nuevas ni que estos casos cubran todos los posibles inputs.
