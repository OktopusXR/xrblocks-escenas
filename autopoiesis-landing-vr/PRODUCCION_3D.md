# Producción 3D de Cosmo Fungi

## Flujo

1. Modelar cada entidad en Blender a partir del storyboard. Definir antes su silueta, cavidades y material a tres distancias. Mantener escalas en metros y origen cerca del centro visual.
2. Exportar solo la pieza seleccionada a GLB. Mantener materiales Principled compatibles con glTF, normales, nombres y UV si los mapas lo requieren. Nácar r2 usa pigmento por vértice, un material con capa satinada, y ninguna textura externa.
3. Cargar el GLB con el cargador de la misma versión de Three.js que usa la aplicación. La iluminación, la atmósfera y el movimiento de escena se controlan en WebXR. El archivo define la forma y su material base.
4. Comparar la revisión nueva con `?nacre=baseline` en el mismo vestíbulo. Evaluar silueta, volumen, lectura de los cantos, contraste y estabilidad en Quest 3. El pie de la página muestra la revisión. Si el modelo falla al cargar, la aplicación muestra que volvió al Nácar procedural.
5. Usar la captura y los intervalos de cuadros del pase de 15 s para decidir complejidad de Coral y Jade. Si futuras piezas necesitan mapas grandes, probar KTX2 y medir carga y memoria en el visor.

## Reproducir y editar Nácar

Desde la raíz del repositorio, ejecutar con Blender 4.3 o posterior. El generador se ejecuta sobre la escena inicial de Blender en segundo plano.

```sh
blender --background --python autopoiesis-landing-vr/source/build_nacar.py -- autopoiesis-landing-vr/assets/nacar-r2.glb
```

Para esculpir encima, importar `assets/nacar-r2.glb` desde Blender. El generador Python conserva la construcción de los estratos, el espesor y los pigmentos. Si quieres conservar cambios manuales, trabaja sobre un archivo .blend y exporta una nueva revisión del GLB.

- Nácar r2 tiene 9.024 triángulos y ocupa 218.416 bytes. Es la primera pieza hecha con el flujo Blender → GLB → WebXR.
- [Project Flowerbed: producción y optimización de recursos](https://developers.meta.com/vr/blog/project-flowerbed-a-webxr-case-study/)
- [Ontik: código de atmósfera en Three.js, WebXR y GLSL](https://github.com/danrezi-gif/Ontik-vr-shader-experience)
- [Documentación de GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html)
