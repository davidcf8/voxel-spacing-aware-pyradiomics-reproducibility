# Punto 1 — Reproducción

El runner completo terminó PASS en las nueve comprobaciones: compatibilidad, isotropía, activación anisótropa, redondeo, discretización, resampling, geometría/éxito del perfilado y verificación de tablas publicadas. El runner compara algunos resúmenes numéricos, no cada valor publicado; su alcance exacto consta en `archive_copy/results/rerun/end_to_end_checks.csv`. Los tiempos y memoria históricos no se consideran cantidades reproducibles exactamente.

Se ejecutaron **3563 pruebas upstream A** y **3563 pruebas B** sobre la implementación modificada con la configuración por defecto. Ambas pasaron. Esta ejecución distingue los dos escenarios que no estaban demostrados por el log histórico. Procedencias Python y extensiones C: `import_provenance_A.json` y `import_provenance_B.json`; JUnit y logs conservados. Se corrigió un fallo ambiental de readline/libedit con un shim del lanzador pytest y se aportaron fixtures oficiales autorizadas. El build local incorpora metadatos de distribución de su versión declarada para la prueba de empaquetado; no altera fórmulas ni pruebas upstream.

La descarga del repositorio aportada durante esta ejecución es idéntica a la copia limpia: 273 archivos y cero diferencias SHA-256.

## Equivalencia NN alineada

Cuatro espaciados z,y,x: (2,1,1), (3,1,1), (5,1,1), (3,2,1), dos esquemas de discretización. Se mantiene la misma celda física: origen fino = origen nativo + (h - s)/2, tamaño fino = tamaño nativo x q. Interpolación NN tanto para intensidad como para máscara. El código aplica esta fórmula en coordenadas x,y,z de SimpleITK.

Arrays y máscaras: igualdad exacta. Niveles discretizados dentro de ROI: igualdad exacta. Matrices y valores: GLRLM 128/128, GLDM 112/112 y GLSZM 128/128 equivalentes; GLCM 0/192 y NGTDM 0/40 equivalentes en estos casos. Tolerancia por feature: rtol=1e-10, atol=1e-12; diferencias relativas solo cuando |referencia|>1e-12. Véanse `nearest_equivalence_features.csv` y `nearest_equivalence_levels.json`.

Esto demuestra equivalencia condicionada a factores enteros, origen, campo de visión, máscara y discretización equivalentes; no demuestra equivalencia universal con cualquier llamada a un resampler. Con ratios no enteros se representa una geometría redondeada. La comparación archivada con origen sin desplazar conservaba resultados de algunas familias, pero no igualdad de arrays completos.
