# Punto 9 — Rendimiento y salvaguardas

348 ejecuciones principales en procesos aislados: cuatro geometrías, tres repeticiones y métodos/familias aplicables. Se añaden 45 ejecuciones GLSZM con array fijo 40x40x40 y factores R=1,3,6,7,25. El reloj incluye conversión/extracción y resampling cuando corresponde; excluye cargar el archivo de entrada e iniciar Python. RSS usa resource.getrusage(RUSAGE_SELF).ru_maxrss: bytes en macOS, incluyendo Python, SimpleITK, NumPy y asignaciones nativas. El pico incorpora importaciones e input; no es memoria incremental de una única matriz.

En R=25, el array fijo muestra mediana ~0.0503 s para GLSZM original expandido frente a ~0.00437 s analítico, unos 11.5x en este caso. Pico máximo observado de tres repeticiones: ~165.4 MiB frente a ~135.3 MiB. Son microbenchmarks locales, no garantías de aceleración para otras ROIs o equipos. Las tablas registran cada repetición y deben prevalecer sobre cifras redondeadas.

La salvaguarda experimental estima arrays más matrices densas (incluido Ng x N_ROI expandido para GLSZM), añade margen y usa presupuesto de 2 GiB y 20 millones de vóxeles expandidos. Se ejecuta antes de expansión; no cambia el original. Sus ejemplos excedidos se omiten sin asignar arrays. maximumExpansionFactor=1000 limita el producto relativo, pero por sí solo no controla memoria absoluta. Una prueba verifica la excepción en R=1001.

Las estimaciones son conservadoras y aproximadas; no sustituyen al pico real ni garantizan ausencia de OOM para cualquier entrada. No se provocó agotamiento de memoria. El equipo auditado es Apple M1 Pro con 16 GiB. La reproducción antigua medía tracemalloc: no debe etiquetarse como RSS del proceso.

## Filtros y alcance

La copia limpia publicada tiene imageoperations.py idéntico al upstream fijado. LoG, LBP2D/3D, wavelet, gradient y demás transformaciones conservan su comportamiento upstream; no reciben una nueva corrección espacial del artefacto auditado. Algunas operaciones upstream ya usan geometría física de SimpleITK: eso no constituye una modificación nueva. First-order y shape no se modificaron; shape ya utiliza espaciado como upstream.

Las modificaciones LoG/LBP3D atribuidas en el manuscrito existen en otra rama local, pero no en esta descarga publicada. Las cinco familias de textura pueden recibir imágenes filtradas, aunque la nueva validación física aquí ejecutada usa solo imágenes originales. No se demuestra robustez general de cada filtro ni de voxel-based extraction; la expansión de GLRLM/GLDM/GLSZM voxel-based no está implementada.
