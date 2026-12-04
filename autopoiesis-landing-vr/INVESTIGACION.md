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

## 4 de diciembre · Legibilidad de las cavidades de Jade

Regeneré el GLB reproduciblemente. Medí la proyección ortográfica de la malla con rayos BVH sobre una cuadrícula 128 × 128 de 3 × 3 unidades, cada 45° en azimut y en dos inclinaciones (horizontal y aproximadamente 16°). Conté regiones de fondo de al menos ocho píxeles completamente rodeadas por la silueta, con conectividad de cuatro vecinos. La prueba mide aperturas proyectadas; por sí sola no mide composición VR, detalle material ni fluidez.

En 13 de 16 vistas apareció al menos una abertura. Las vistas horizontales de 90° y 270° y la inclinada de 90° no mostraron cavidades dentro de ese umbral. La vista horizontal 0° presenta tres aberturas (223, 151 y 132 píxeles), frente a dos menores a 45° (53 y 34). La preferencia de encuadre depende de la orientación inicial, aunque el objeto se sitúe en un flanco. Para mejorar la lectura en giro se puede cambiar el ángulo de uno de los estratos, repetir este ensayo y elegir por apertura mínima aceptable junto con vista artística. Este vector de métricas reproducibles sirve para acotar una búsqueda de parámetros antes de incorporar embeddings u optimización bayesiana.

Formato de salida: inclinación como componente del vector, azimut, píxeles de silueta y áreas encerradas.

```text
VIEW 0 0 3215 [223, 151, 132]
VIEW 0 45 2626 [53, 34]
VIEW 0 90 1366 []
VIEW 0 135 2577 [197, 80, 57]
VIEW 0 180 3215 [223, 151, 132]
VIEW 0 225 2626 [53, 34]
VIEW 0 270 1366 []
VIEW 0 315 2577 [197, 80, 57]
VIEW 0.28 0 3119 [232, 53]
VIEW 0.28 45 2375 [80, 9]
VIEW 0.28 90 1661 []
VIEW 0.28 135 2662 [341, 123]
VIEW 0.28 180 3218 [482, 168, 31]
VIEW 0.28 225 2658 [279, 98]
VIEW 0.28 270 1650 [31]
VIEW 0.28 315 2495 [173, 19]
```

Añadir al generador anterior para reproducir el ensayo geométrico.

```python
from mathutils.bvhtree import BVHTree
from collections import deque
tree=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
size=128
for elev in (0,.28):
 for deg in (0,45,90,135,180,225,270,315):
    a=math.radians(deg)
    forward=Vector((math.sin(a),math.cos(a),elev)).normalized()
    right=forward.cross(Vector((0,0,1))).normalized()
    up=right.cross(forward).normalized()
    mask=set()
    for y in range(size):
        for x in range(size):
            origin=-4*forward+((x+.5)/size-.5)*3*right+((y+.5)/size-.5)*3*up+Vector((0,0,.18))
            if tree.ray_cast(origin,forward,8)[0] is not None: mask.add((x,y))
    empty={(x,y) for y in range(size) for x in range(size)}-mask
    areas=[]
    while empty:
        start=empty.pop();queue=deque([start]);area=0;touch=False
        while queue:
            x,y=queue.popleft();area+=1
            touch |= x in (0,size-1) or y in (0,size-1)
            for q in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if q in empty: empty.remove(q);queue.append(q)
        if not touch and area>=8: areas.append(area)
    print('VIEW',elev,deg,len(mask),sorted(areas,reverse=True))
```

## 4 de diciembre · Barrido de inclinación de Jade

Cambié solo el último valor de la tercera tupla de estratos (tilt, radianes), con la misma semilla, remallado y conjunto de 16 proyecciones que en el ensayo previo. Para repetir, sustituir 0.8 por 0.4, 1.1 o 1.35 en esa tupla y ejecutar el generador con el ensayo de rayos.

| Inclinación | Componentes | Triángulos | Vistas con abertura | Suma de píxeles de aberturas |
|---|---:|---:|---:|---:|
| 0,40 | 1 | 14.264 | 13/16 | 3.377 |
| 0,80 (base) | 1 | 14.000 | 13/16 | 3.973 |
| 1,10 | 1 | 13.840 | 13/16 | 4.270 |
| 1,35 | 2 | — | — | — |

A 1,10 se obtuvieron 7,5 % más píxeles de abertura sumados que en la base, con 160 triángulos menos. Las mismas tres direcciones siguen cerradas. A 1,35 el control de conectividad detuvo el candidato antes de exportar. Los píxeles son una métrica geométrica de pantalla ortográfica, no un juicio de forma final ni una medida de coste en Quest. Para el A/B visual, comparar 0,80 y 1,10. Para investigar aperturas laterales, cambiar el eje de un estrato o agregar una abertura oblicua y evaluar cobertura angular antes de maximizar el área acumulada. Este barrido es una búsqueda paramétrica determinista. Sin entrenamiento, inferencia ni optimización bayesiana.

## 4 de diciembre · Variante de Jade legible alrededor de la pieza

Probé seis rotaciones en torno a Z, aplicadas a un solo estrato sobre la base de inclinación 0,80. Los seis candidatos conservaron una componente y pasaron la comprobación de aristas manifold del generador. Repetí las 16 vistas con las mismas condiciones. Identificadores en orden: estrato 0 a +0,55 y +1,00 radianes, estrato 1 a −0,55 y +1,00, estrato 2 a +0,70 y +1,25.

```text
/tmp/ax0.log ['RESULT 1 -6 14230'] 15 4149
/tmp/ax1.log ['RESULT 1 -6 14666'] 16 4229
/tmp/ax2.log ['RESULT 1 -6 14660'] 14 3863
/tmp/ax3.log ['RESULT 1 -10 15242'] 13 3491
/tmp/ax4.log ['RESULT 1 -10 14610'] 16 3708
/tmp/ax5.log ['RESULT 1 -8 14388'] 16 3645
```

La variante 1 ofrece la mejor combinación observada de cobertura (16/16) y área proyectada de aberturas (4.229 píxeles acumulados entre los candidatos 16/16), con 14.666 triángulos. En los cuatro perfiles en que entren dos alturas y dos azimuts, las áreas sumadas por vista son 238, 238, 154 y 36 píxeles. La base tenía 0, 0, 0 y 31. La variante 5 conserva 16/16 con 278 triángulos menos, pero menor área acumulada. Elegir variante 1 para la primera comparación de arte con r9. Esta selección es una comparación pequeña de parámetros y no un resultado de entrenamiento.

Para reproducir la variante 1, dentro del bucle de puntos del generador, después de asignar v.co y antes de v.radius:

```python
if j == 0:
    dx, dy = v.co.x - x, v.co.y - y
    v.co.x = x + dx * math.cos(1.0) - dy * math.sin(1.0)
    v.co.y = y + dx * math.sin(1.0) + dy * math.cos(1.0)
```

Pendiente comparación en pantalla con pigmento y luz y luego en Quest. La lectura se refiere a proyecciones de malla a ocho azimuts y dos alturas, sin garantía para todos los ángulos intermedios.

## 4 de diciembre · Lectura visual del ensayo de Jade

Rendericé seis imágenes en Blender Workbench a 384 × 384, cámara ortográfica de 3,1 unidades a distancia horizontal 4 y altura 0,65, objetivo z=0,18, azimuts 0°, 90° y 135°. Comparé base y estrato 0 rotado +1 radián bajo iluminación de estudio y material Jade idénticos. Inspeccioné las imágenes de perfil a 90° y la variante a 135°. El perfil confirma visualmente que la rotación deja una apertura amplia visible. A 135° la variante exhibe huecos diferenciados. En ambas versiones las secciones redondas uniformes hacen que la forma se lea como aros gruesos enlazados. La mejora en apertura sirve para escoger la topología, y la lectura ornamental todavía pide trabajo de dirección artística.

Para el siguiente candidato, conservar el ángulo de la variante seleccionada, aplanar secciones en zonas específicas y variar grosor por estrato. Guiar una transición continua entre costra opaca y velo nacarado en un borde, evitando tapar las cavidades. Reducir los brillos amplios que acentúan el aspecto tubular. Repetir la vista de perfil con el mismo encuadre. Las imágenes son previsualizaciones de modelado de Blender. Sin A/B contra r9 en Three.js y sin prueba de Quest o medición de FPS.

## 4 de diciembre · Jade con sección elíptica

Conservé el giro de +1 radián del estrato 0. Sustituí el perfil redondo de las tres curvas por un perfil cerrado de 16 puntos en una curva Blender 2D, asignada con `c.bevel_mode='OBJECT'; c.bevel_object=bevel`. Sus puntos se generan con `(.15*cos(a), .13*factor*sin(a), 0, 1)`. Repetí remallado y rayos con el mismo protocolo. A factor 0,55 se separaron dos componentes y se detuvo la exportación. A 0,72 quedó una sola malla manifold con 14.126 triángulos y aperturas en 16/16 vistas. Son 540 triángulos menos que el perfil redondo rotado. A perfil horizontal de 90° se registró una abertura de 261 píxeles frente a 238 del candidato redondo.

```text
/tmp/flat-0.55.log:AssertionError: (2, -4)
/tmp/flat-0.72.log:RESULT 1 -6 14126
/tmp/flat-0.72.log:VIEW 0 0 2935 [249, 154, 52]
/tmp/flat-0.72.log:VIEW 0 45 2207 [80, 68]
/tmp/flat-0.72.log:VIEW 0 90 1708 [261]
/tmp/flat-0.72.log:VIEW 0 135 2711 [268, 75, 40]
/tmp/flat-0.72.log:VIEW 0 180 2935 [249, 154, 52]
/tmp/flat-0.72.log:VIEW 0 225 2207 [80, 68]
/tmp/flat-0.72.log:VIEW 0 270 1708 [261]
/tmp/flat-0.72.log:VIEW 0 315 2711 [268, 75, 40]
/tmp/flat-0.72.log:VIEW 0.28 0 2722 [456, 65]
/tmp/flat-0.72.log:VIEW 0.28 45 2272 [142, 27, 22, 20]
/tmp/flat-0.72.log:VIEW 0.28 90 2285 [127, 18, 17]
/tmp/flat-0.72.log:VIEW 0.28 135 2757 [452, 40]
/tmp/flat-0.72.log:VIEW 0.28 180 3098 [237, 148, 39]
/tmp/flat-0.72.log:VIEW 0.28 225 2287 [129]
/tmp/flat-0.72.log:VIEW 0.28 270 1745 [63]
/tmp/flat-0.72.log:VIEW 0.28 315 2468 [301, 43]
```

Esta variante permite reducir la circularidad de las secciones conservando la lectura de aberturas del diseño rotado. El umbral de conectividad observado depende también de la resolución del remallado. Falta comparar imágenes con idéntica iluminación antes de adoptar el cambio y validar Three.js/Quest. Ensayo geométrico, sin inferencia ni entrenamiento.

## 4 de diciembre · Evaluación visual del perfil elíptico

Rendericé el perfil circular rotado y el elíptico 0,72 a 90° y 135° con la misma cámara Workbench del ensayo anterior. Al inspeccionar el par de 90°, la elipse perfila mejor el borde superior y mantiene la apertura principal. A 135° la elipse conserva dos cavidades dominantes, pero los aros siguen siendo reconocibles. Para el hackatón usar esta geometría como soporte de un único sector. La dirección de arte necesita un borde irregular con pigmento localizado y una membrana que nazca de zonas de unión. La elipse por sí sola no alcanza la materialidad del storyboard.

Orden de integración propuesto en rama experimental: (1) asegurar dramaturgia completa en la sesión única existente, (2) comparar Jade elíptico con r9 en el flanco manteniendo el mismo encuadre, (3) aplicar un único velo después de comprobar profundidad, (4) distribuir Coral, Jade y Nácar a distintos azimuts y alturas y preservar corredor de entrada. No se probaron shaders nuevos ni hardware en este ensayo.

## 4 de diciembre · Informe consolidado

Decisión: producir la secuencia completa desde r9 y probar un solo sector con Jade elíptico antes de cambiar el resto. Conservar el menú como entrada, manos nativas, referencia espacial y una sola sesión Three.js 0.186/WebXR. La rama de producción quedó comprobada en b4bc8b73.

| Ruta | Resultado esperado | Evidencia y decisión |
|---|---|---|
| Estratos minerales | Jade poroso y sólido, pigmento localizado y un velo que nace de una unión. Coral cálido y Nácar perlado a otras alturas y azimuts. | Blender produjo una malla elíptica conectada de 14.126 triángulos con aperturas en 16/16 vistas muestreadas. Cuatro renders A/B respaldan conservar el perfil, con trabajo de arte pendiente para evitar la lectura de aros. Primera opción. |
| Imagen a malla | Usar TripoSR local con referencia autorizada y convertir una silueta elegida en GLB editable. Panorama exclusivamente para fondo e iluminación. | Evaluación documental. TripoSR publica MIT y ~6 GB de VRAM. Hunyuan3D ofrece síntesis PBR con mayores requisitos y licencia propia. No hacer de la reconstrucción una dependencia de entrega. |
| Material vivo | Mapas exportados de un autómata celular neuronal para animar crecimiento y reparación en un shader. | Evaluación documental. Requiere inferencia o entrenamiento, revisión de licencia de pesos y validación de costuras. Para el minuto de entrega, simular un pulso con el shader existente. |

Ejemplos: cargar el Jade como GLB con GLTFLoader en un solo flanco, escalar y orientar en un grupo de escena. Usar una malla opaca para escribir profundidad, un velo de área acotada y hebras en Line2 pegadas al borde. Partículas con la geometría Points existente, sin aumentar densidad en el primer A/B. Repetir un recorrido de mirada de 360° con idéntica luz, resolución y posición; recoger p50/p95 de intervalos con CPU/GPU separados si existe herramienta física. Referencias de implementación: [Ontik](https://github.com/danrezi-gif/Ontik-vr-shader-experience), [Flowerbed](https://developers.meta.com/vr/blog/project-flowerbed-a-webxr-case-study/), [perfilado de Meta](https://developers.meta.com/vr/documentation/web/webxr-perf-workflow/) y [Growing Neural Cellular Automata](https://distill.pub/2020/growing-ca/).

### Orden de producción

1. El Encuentro revela un flanco por proximidad o temporizador seguro.
2. OBSIDIAN introduce una pausa oscura y un pulso ámbar breve, sin mover el punto de vista.
3. Cosmo Fungi dura 60 segundos desde la entrada en ese estado. Propuesta de corte: 0–15 s apreciación de las formas, 15–40 s intercambio de pulsos entre sectores, 40–60 s disipación. La interacción puede modular luz o intensidad sin reiniciar el reloj.
4. Cierre atenúa partículas y luz, devuelve la acción de salir o reiniciar. Probar salidas desde todas las fases y volver a entrar. Verificar cero movimiento forzado, manos legibles y continuidad al girar.
5. Antes de adoptar cambios, contrastar r9 y un Jade en Quest. Si falta tiempo, terminar los estados con la escena r9 y tratar Jade como mejora reversible.

Hecho: chequeo JS r9, generación GLB, medidas geométricas multivista, barridos de forma y renders Workbench. Pendientes: integrar en Three.js, estereoscopía, FPS físicos, perfil GPU e inferencia o entrenamiento. La búsqueda ejecutada fue paramétrica. Embeddings y optimización bayesiana se reservan para cuando haya suficientes comparaciones humanas y métricas repetidas.
