# Punto 5 — Pesos

r=||a*s||/||a|| tiene unidades de longitud. rho=||a*s||/(min(s)*||a||) es adimensional. Se evaluaron p=0,0.5,1,2,4 y exp(-(rho-1)). GLCM agrega características por dirección; NGTDM normaliza pesos dentro del vecindario válido de cada vóxel. Las opciones existentes de PyRadiomics fusionan matrices; son definiciones diferentes, no matemáticamente inválidas.

Pruebas con distancias 1 y 2: todas las variantes adimensionales pasan isotropía, permutación de ejes y escalado uniforme en los casos evaluados. La ruta experimental isotrópica se ejecuta explícitamente. La variante original falla 30/232 comprobaciones de invariancia de escala a tolerancia estricta, todas relacionadas con NGTDM y su regularización en unidades de longitud; se conservan las magnitudes exactas en `invariance.csv`. No es evidencia de grandes errores clínicos.

Con 13 direcciones 3D y p=1, las cuatro direcciones en plano acumulan 4/13 en isotropía y aproximadamente 0.602 en razón5 y 0.676 en razón7. El peso redistribuye contribuciones sin crear observaciones a un lag físico común. Se exportan lag, offset, rho y peso por dirección, incluyendo distancias mayores que uno. Las diferencias de contorno se verifican en los casos irregulares.

Los resultados empíricos de cada p frente a la referencia están en la estadística completa; ningún p se selecciona como óptimo para sustituir la implementación original. La fórmula exponencial también es una variante prespecificada sin parámetro ajustado.
