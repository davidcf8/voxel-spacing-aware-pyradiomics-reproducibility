# Punto 4 — Protocolo congelado y alcance

Configuración completa en `configs/full.json` y hash/timestamp en `configs/full_freeze.json`. Diez clases, tres realizaciones (30 objetos), 15 geometrías y binWidth 10/25/50 con discretización común y convencional: 2700 adquisiciones. Piloto separado: seed9001, 16 casos y 14256 valores; ningún peso se optimizó con el piloto ni con la evaluación.

El objeto latente ocupa una malla de celdas de 0.25 mm en un dominio de 40 mm. El campo de adquisición nominal es 32 mm; el número de vóxeles se redondea para cada espaciado y la malla se centra en el mismo origen físico. El campo de visión real es n*s y puede variar ligeramente; la ROI cabe dentro de todos los campos. La integración usa matrices de solapamiento entre celdas para promediar volumen; por tanto incorpora filtro de caja antes de decimar. No se añade PSF gaussiana. El latente es una aproximación discreta fina, sin estudio de convergencia respecto de su resolución.

La misma máscara física latente se rasteriza mediante ocupación >=50%. Intensidad de fondo=0; se incluye mezcla en el borde. En un suplemento se utiliza una caja física central para reducir cambios en el borde del objeto, sin garantizar exactamente el mismo número de vóxeles ni volumen por rasterización. El ruido gaussiano se añade después del promedio, con sigma 0/2/5 según realización. Los factores tamaño, frecuencia, correlación, orientación, contraste y ruido varían conjuntamente en la cohorte principal; no permiten atribuir causalidad a cada factor. El suplemento cruza explícitamente tres niveles de ruido con cuatro geometrías y dos máscaras en tres objetos.

SimpleITK usa xyz; todos los arrays y configuraciones de este workflow usan zyx. Las coordenadas físicas están en mm. Las semillas de campo usan seed+10000*índice_de_clase; las de ruido incorporan un desplazamiento determinista por geometría. Parámetros completos se guardan por objeto. El contraste con referencia es descriptivo del mismo objeto, no biológico ni clínico.

## Métodos

Native y original voxelSpacing usan la versión auditada. NN, lineal y B-spline reconstruyen intensidades hacia 1 mm isotrópico; todas las máscaras usan NN. El campo de visión reconstruido se redondea y centra explícitamente. Un suplemento separa el objetivo fijo 1 mm del objetivo por imagen h=min(s).

Slice2D promedia, con igual peso, características de cortes con >1 vóxel de ROI; omite valores indefinidos al promediar. Pooled25D acumula las matrices de todos los cortes con vecindarios/runs/componentes restringidos al plano: GLCM y GLRLM conservan separación angular y después promedian características; GLSZM, GLDM y NGTDM agrupan sus conteos. No se afirma equivalencia con todos los esquemas IBSI 2D/2.5D.

Pesos euclidean, manhattan, infinity y no_weighting se aplican solo a GLCM/GLRLM y fusionan matrices según PyRadiomics. GLSZM analítico y físico se aplican solo a GLSZM. Las seis variantes rho se aplican solo a GLCM/NGTDM; son variantes experimentales separadas. La tabla no rellena combinaciones no definidas.

Discretización común: límites fijos anclados en múltiplos de binWidth, con un borde inferior que cubre -50. Esto conserva etiquetas compartidas aunque algunas no estén ocupadas. Convencional: floor(intensidad/binWidth)-mínimo_floor_ROI+1. El adaptador introduce los arrays discretizados de manera explícita en las clases, sin alterar código fuente. Se guardan histogramas, niveles ocupados, intensidad, tamaño y volumen de ROI por caso. El benchmark usa imágenes originales, sin filtros derivados.
