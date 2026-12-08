# Punto 3 — Replicación, GLSZM y dependencias

## GLSZM analítico

Con conectividad 26, cada vóxel se sustituye por un bloque conectado. Dos bloques se tocan con conectividad 26 exactamente cuando sus vóxeles padre se tocaban; un hueco de al menos un vóxel no desaparece. Por tanto, cada zona de n vóxeles pasa a R*n subceldas y el número de zonas por nivel no cambia. Esto exige replicación rectangular uniforme de imagen y máscara.

Se verificaron 23 arrays (11 manuales y 12 aleatorios), cinco factores q y las 16 características: **1840/1840 comparaciones** pasan, con topología de zonas preservada. Se incluye el caso matemático q=(2,2,2) como expansión explícita; no debe confundirse con el modo original, que para espaciado isotrópico usa q=(1,1,1).

| Características | Transformación para factor t |
|---|---|
| SmallAreaEmphasis, SmallAreaLowGrayLevelEmphasis, SmallAreaHighGrayLevelEmphasis | /t^2 |
| LargeAreaEmphasis, LargeAreaLowGrayLevelEmphasis, LargeAreaHighGrayLevelEmphasis, ZoneVariance | x t^2 |
| ZonePercentage | /t |
| Las otras ocho | Sin cambio |

Para la variante analítica equivalente, t=R=producto de q. `runtime.glszm_transform` aplica las identidades a características nativas sin expandir arrays. No sustituye el método original; se identifica como `analytical_glszm`.

## Variante de volumen físico

Para volúmenes de zona en mm^3, t=V_voxel=sx*sy*sz. Las características de tamaño pequeño tienen unidades mm^-6; las de tamaño grande y ZoneVariance, mm^6. ZonePercentage se convierte en densidad de zonas por volumen de ROI (mm^-3), no en una proporción convencional. Las ocho características independientes del tamaño permanecen sin cambio. Los niveles discretizados se tratan como etiquetas adimensionales.

Puede usarse t=V_voxel/V0 con V0 fijo, por ejemplo 1 mm^3, para obtener descriptores adimensionales respecto de esa unidad de referencia. Esto no los convierte en las definiciones IBSI originales. Los valores con V0=1 mm^3 son numéricamente iguales a los calculados en mm^3, pero su interpretación debe declarar V0. La variante `physical_volume_glszm` se evalúa separadamente; no corrige por sí misma la mezcla de intensidades por volumen parcial ni los cambios de topología por adquisición.

## GLRLM

Para un run de longitud n paralelo al eje k, la expansión produce runs de longitud q_k*n y multiplicidad producto(q_j, j!=k). La identidad se verifica mediante aserciones de distribuciones por eje en los casos manuales. Las direcciones diagonales atraviesan escalones de bloques y pueden producir longitudes y multiplicidades distintas; no se propone una fórmula cerrada general. Todas las distribuciones por dirección se exportan en `glrlm_directional_runs.csv`.

## GLDM

Cada subcelda puede tener vecinos del mismo padre que nunca fueron observaciones independientes. Para un vóxel aislado y q=(3,1,1), dependencia media=7/3, vecinos del mismo padre=4/3 y vecinos de otros padres=0. El 100% de la dependencia añadida excluyendo el centro es intraparental. En el damero de prueba, la fracción intraparental es 20%; en el volumen constante, 9.44%. Se exportan distancias 1 y 2, alpha=0/1 y los cinco patrones, sin equiparar subceldas a nuevas mediciones físicas. El efecto procede de la representación geométrica combinada con la hipótesis de retención de orden cero.
