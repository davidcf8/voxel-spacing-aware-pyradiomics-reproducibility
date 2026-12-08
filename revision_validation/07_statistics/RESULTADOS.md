# Punto 7 — Resultados estadísticos

Se generaron 80 190 grupos de acuerdo por feature, método, geometría y discretización. Cada grupo compara la misma característica entre 30 objetos y su adquisición de referencia isotrópica de 1 mm. Las tablas incluyen n, bias, MAE, RMSE, CCC de Lin, ICC(A,1), Spearman y MAE normalizado. Spearman es asociación de rangos, no acuerdo.

Análisis principal: bins comunes de anchura 25; las 14 geometrías distintas de (1,1,1) se promedian dentro de cada objeto antes del bootstrap. Incluye cambios de resolución isotrópica y anisotrópica: no es exclusivamente un estudio de espesor. La escala de normalización es IQR entre referencias de objetos; si degenera, mediana del valor absoluto; si ambas degeneran se deja sin normalizar. Se mantienen los errores absolutos.

Original frente a native: **41 mejoran, 23 empeoran, 11 equivalentes**, según deltaMAE y tolerancia predefinida, no según significación estadística. Son 54.7%, 30.7% y 14.7%. Bootstrap pareado por objeto, 1000 remuestreos, semilla 20261201; intervalos puntuales del 95%, no simultáneos. No se realizan pruebas masivas de hipótesis ni se presentan p-values. Un intervalo que cruza cero no respalda una diferencia concluyente, aunque el efecto puntual reciba etiqueta improved/worsened.

| Familia | Mejoran | Empeoran | Equivalentes |
| --- | --- | --- | --- |
| glcm | 22 | 2 | 0 |
| gldm | 9 | 2 | 3 |
| glrlm | 6 | 10 | 0 |
| glszm | 1 | 7 | 8 |
| ngtdm | 3 | 2 | 0 |

Media de error absoluto normalizado, agrupada por familia, métodos principales:

| family | aware_original | bspline | linear | native | nearest |
| --- | --- | --- | --- | --- | --- |
| glcm | 0.5226 | 0.48234 | 0.55763 | 0.71894 | 0.40477 |
| gldm | 1.5212 | 0.65917 | 0.68544 | 1.5369 | 0.65678 |
| glrlm | 1.5226 | 0.86657 | 0.94991 | 1.356 | 0.79275 |
| glszm | 2.8329 | 0.85347 | 0.91492 | 1.2257 | 1.0047 |
| ngtdm | 2.7443 | 0.50975 | 0.49891 | 2.5618 | 0.46428 |

Estas medias dependen de la escala robusta, del conjunto de features y de objetos; no son una medida universal de calidad. La tabla completa permite identificar las características que dominan cada resumen. Original reduce el promedio GLCM, apenas cambia el promedio GLDM y lo incrementa en GLRLM, GLSZM y NGTDM. El resultado depende del descriptor y del escenario.

NN a objetivo fijo 1 mm y la expansión original hacia h=min(s) no tienen siempre el mismo objetivo. Las 33 120 comparaciones de tres familias con s=(2,1,1),(3,1,1),(5,1,1),(7,1,1), todos los objetos y discretizaciones, coinciden; fuera de esas condiciones pueden diferir por target, campo de visión redondeado y discretización. No debe interpretarse su diferencia agregada como negación de la equivalencia matemática condicionada.

Las tablas de sensibilidad incluyen geometría, resolución absoluta, clase de objeto, réplica y discretización. El suplemento cruza ruido y máscara en tres objetos: análisis descriptivo sin potencia clínica. Los factores de la cohorte principal están parcialmente confundidos; no se atribuyen efectos independientes a cada factor. Las comparaciones 2 D/2.5 D se refieren a un descriptor operacional 3 D, sin declarar inválidas sus propias definiciones. Volumen físico GLSZM se trata como descriptor nuevo con unidades distintas.
