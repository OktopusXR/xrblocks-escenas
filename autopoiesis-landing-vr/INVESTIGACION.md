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

## 4 de diciembre · Prueba de topología porosa

Ejecutado en Blender 4.3.2 con dos hilos. Tres estratos cerrados de radio variable se fusionan a una resolución vóxel de 0,024 unidades y se reducen al 35 %. El resultado validado es una sola componente con aristas manifold, característica de Euler −8 y 14.000 triángulos. En una superficie cerrada orientable conectada, ese valor equivale a cinco asas topológicas. Es una comprobación geométrica y falta determinar si las aberturas quedan bien encuadradas y son legibles en estéreo. El exportador produjo un GLB sin Draco de 308.996 bytes con una sola primitiva. Blender avisó que Draco no estaba disponible. No se ejecutó inferencia, render comparativo ni medición en visor.

Esta pieza prueba una estructura continua que admite perforaciones sin superponer varios velos. Para el A/B, usar esta malla como Jade en un sector lateral y mantener la variante r9, luz, escala y punto de observación. Después ajustar grosor y forma según el storyboard. Documentación del [remallado de Blender](https://docs.blender.org/manual/en/dev/modeling/meshes/retopology.html).

### Reproducción

Guardar el siguiente código como `/tmp/autopoiesis-pore.py` y ejecutar `blender -b -t 2 -P /tmp/autopoiesis-pore.py`. El generador original se ejecuta sobre la escena inicial de Blender en segundo plano, borra sus objetos y escribe el GLB en /tmp. El resultado usa los colores de la malla experimental y ningún recurso privado.

```python
import bpy, math, bmesh
from mathutils import Vector
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
parts=[]
for j,(x,y,z,a,b,tilt) in enumerate([(-.42,0,0,.68,.46,.55),(.42,.12,.16,.66,.40,-.55),(.08,.04,.45,.50,.30,.8)]):
    c=bpy.data.curves.new('Estrato','CURVE'); c.dimensions='3D'; c.bevel_depth=.13; c.bevel_resolution=3
    p=c.splines.new('POLY'); p.points.add(95); p.use_cyclic_u=True
    for i,v in enumerate(p.points):
        t=i*math.tau/96
        r=1+.17*math.sin(3*t+j)+.10*math.cos(5*t-j)
        v.co=(x+a*r*math.cos(t),y+b*r*math.sin(t)*math.cos(tilt),z+b*r*math.sin(t)*math.sin(tilt)+.08*math.cos(t*2+j),1)
        v.radius=1+.30*math.sin(2*t+j)+.17*math.cos(7*t)
    o=bpy.data.objects.new('Estrato',c); bpy.context.collection.objects.link(o); parts.append(o)
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active=parts[0]
bpy.ops.object.convert(target='MESH')
bpy.ops.object.join()
o=bpy.context.object
o.data.remesh_voxel_size=.024
bpy.ops.object.voxel_remesh()
mod=o.modifiers.new('Reducción','DECIMATE'); mod.ratio=.35
bpy.ops.object.modifier_apply(modifier=mod.name)
for poly in o.data.polygons: poly.use_smooth=True
m=bpy.data.materials.new('Jade'); m.diffuse_color=(.12,.23,.16,1); o.data.materials.append(m)
bm=bmesh.new();bm.from_mesh(o.data)
assert all(e.is_manifold for e in bm.edges)
seen=set(); components=0
for v in bm.verts:
    if v in seen: continue
    components+=1
    stack=[v];seen.add(v)
    while stack:
        for e in stack.pop().link_edges:
            for w in e.verts:
                if w not in seen: seen.add(w);stack.append(w)
chi=len(bm.verts)-len(bm.edges)+len(bm.faces)
assert components==1 and chi<=-2,(components,chi)
o.data.calc_loop_triangles()
print('RESULT', components, chi, len(o.data.loop_triangles))
bpy.ops.export_scene.gltf(filepath='/tmp/autopoiesis-pore.glb',export_format='GLB',use_selection=True)
```
