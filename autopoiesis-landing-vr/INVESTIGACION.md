# Investigación acumulativa · Autopoiesis XR — Cosmo Fungi

## 4 de diciembre · Línea base

Leídos BITACORA, BRIEF, CONTINUIDAD, PRODUCCION_3D e index.html de autopoiesis-xr-bootstrap. El módulo de r9 pasó node --check al extraerlo del HTML. Código base 4dc2e0b, blob index e960d19b46467c12ca9f9ffb526e5fd94cbda8e5. Se conserva Three.js 0.186, WebXR nativo, manos, composición envolvente y el corredor de entrada. La lectura del código y el chequeo sintáctico no aportan FPS físicos.

### Propuestas para comparar

| Variante | Decisión artística y técnica | Coste y riesgo |
|---|---|---|
| Cuerpo poroso esculpido | Un material base opaco con cavidades verdaderas y bordes nacarados más dos velos locales. Filamentos anclados a la superficie. Coral terracota, Jade salvia y Nácar perla/malva. | Blender → GLB. Iteración de horas. Probar a tres distancias y al cruzar los velos. |
| Imagen a malla como bloque inicial | Evaluar TripoSR local con una imagen propia autorizada; escoger por silueta a 0°, 90°, 180° y 270°. Limpiar topología y generar material propio. El panorama separado sólo aporta iluminación o fondo distante. | TripoSR publica MIT y unos 6 GB VRAM por imagen. Hunyuan3D 2.1 publica 10 GB para forma, 21 para textura y 29 para ambas, con licencia comunitaria propia y restricciones territoriales. Sin inferencia ejecutada. |
| NCA como material vivo | Investigar NCA en 2D fuera del visor. Exportar una secuencia corta de densidad o color sobre una malla con relieve propio. Desacoplar crecimiento de posición de cámara. | Referencia de Distill incluye implementación demostrativa. Confirmar licencia de cada artefacto antes de incorporar. Entrenamiento/inferencia sin ejecutar. |

Primera prueba recomendada: lado a lado de un sector actual y una pieza con cuerpo opaco y un solo velo, encuadre y exposición iguales. Comparar silueta, cavidad al acercarse y separación binocular. Medir p50/p95 de intervalos y registrar GPU cuando esté disponible. No atribuir tiempos de cuadro a GPU sin captura. Dejar búsqueda evolutiva para después de una rúbrica fiable y optimización bayesiana para después de mediciones repetidas. Embeddings pueden ordenar candidatos, revisados después por dirección artística y consistencia multivista.

### Fuentes

- [Ontik, Daniel Rezinovsky](https://github.com/danrezi-gif/Ontik-vr-shader-experience), encuadre y atmósfera en Three.js, WebXR y GLSL.
- [Meta Project Flowerbed](https://developers.meta.com/vr/documentation/web/web-sample-project-flowerbed/), flujo glTF/KTX2 y navegador Quest.
- [TripoSR](https://github.com/VAST-AI-Research/TripoSR) y [Hunyuan3D 2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1).
- [Growing Neural Cellular Automata](https://distill.pub/2020/growing-ca/).
- [Meta WebXR Performance](https://developers.meta.com/vr/documentation/web/webxr-perf-bp/), control de transparencias y sobre-dibujo.

Siguiente paso: construir la variante de cuerpo poroso en un sector aislado y documentar un A/B reproducible. Las escenas de El Encuentro, OBSIDIAN, los 60 segundos y cierre deben compartir el mismo espacio XR.
