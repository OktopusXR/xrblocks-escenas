# BITÁCORA TÉCNICA — AUTOPOIESIS XR
**Registro inicial: 3 de diciembre de 2026 · Base reproducible del desarrollo**

## 1. URLs que deben recordarse y para qué sirven

**URL BASE DE DESARROLLO VISUAL / MENÚ ORIGINAL**  
https://oktopusxr.github.io/xrblocks-escenas/autopoiesis-menu/

Código: `autopoiesis-menu/index.html`  
Esta es la **puerta de entrada y referencia del menú original** con las dos rutas de laboratorio (Hito 01 y OBSIDIAN). Al desarrollar el nuevo landing conservar la posibilidad de volver al menú y comparar las versiones. No confundir el menú HTML con una escena VR.

**URL BASE TÉCNICA VALIDADA EN META QUEST 3 (VR + MANOS)**  
https://oktopusxr.github.io/xrblocks-escenas/autopoiesis-quest-hands/

Código: `autopoiesis-quest-hands/index.html`  
Es la **referencia de implementación para cualquier nueva escena inmersiva**. El usuario confirmó dentro del navegador de Meta Quest 3 que pudo entrar en VR, ver el objeto turquesa y visualizar ambas manos. No se han validado todos los gestos, colisiones ni nuevos prototipos.

**Prototipo de transición, aún experimental**  
https://oktopusxr.github.io/xrblocks-escenas/autopoiesis-obsidian/  
Código: `autopoiesis-obsidian/index.html`. No está confirmado el resultado de las interacciones en el visor.

**Nueva ruta de trabajo propuesta para landing + vestíbulo VR**  
`autopoiesis-landing-vr/` — especificación: [BRIEF.md](./BRIEF.md). No declarar publicada/funcional una página de esta carpeta hasta crear su `index.html` y probarla.

Repositorio: https://github.com/OktopusXR/xrblocks-escenas  
Rama de trabajo: `autopoiesis-xr-bootstrap`

## 2. Cómo está implementada la base VR comprobada

Al revisar el código fuente del Hito 01 se comprueban estos elementos:

- Librería Three.js v0.186.0 y `XRHandModelFactory`.
- Un `THREE.WebGLRenderer` con `renderer.xr.enabled = true`; la cámara y la escena se renderizan en un bucle `renderer.setAnimationLoop(...)`.
- La entrada a VR solicita `navigator.xr.requestSession('immersive-vr', { optionalFeatures: ['local-floor','hand-tracking'] })` desde el clic del usuario, y conecta el resultado mediante `renderer.xr.setSession(session)`.
- Las manos se obtienen con `renderer.xr.getHand(0/1)` y reciben modelos visuales creados con `XRHandModelFactory`.
- Escultura turquesa e iluminación como elementos de prueba; **la esfera turquesa no es la identidad estética definitiva de Cosmo Fungi**.
- Un botón de salida finaliza la sesión; gestión de estados y mensajes básicos.

**Regla:** preservar exactamente esta base en su ruta original. Hacer trabajo nuevo en una carpeta separada, reutilizar el patrón exitoso de una sola sesión, un solo renderizador y ambas manos. No cambiar de motor ni alterar el código original como atajo.

## 3. Registro de intentos anteriores — para no repetir problemas

Las pruebas XR Blocks con `xb.init()`, su botón de entrada y los intentos de entrada custom mostraron errores de soporte/entrada en Quest Browser. El navegador sí llegó a declarar `immersive-vr: true`. Eso no valida XR Blocks inmersivo en Quest. La ruta que sí funcionó con manos fue Three.js + WebXR nativo. XR Blocks sigue como objetivo técnico documentado pero requiere una **prueba de paridad** (VR + manos + menú) independiente antes de sustituir la ruta funcional.

## 4. Objetivo de continuidad

Crear un **landing HTML accesible** y después un **vestíbulo VR auténtico**, manteniendo el mismo circuito de entrada usado por la base Hito 01.

- Landing: `AUTOPOIESIS XR / COSMO FUNGI`, selección ES/EN, subtítulos ON/OFF, botón de entrar, sección Sobre la obra y acceso al laboratorio.
- VR: skybox 360° **abisal abstracto**, con #0D1114 como base; veladuras sutiles salvia, malva, perla y ámbar. No estrellas genéricas, galaxias ni paisajes.
- Escena VR: manos visibles, volúmenes escultóricos genuinamente 3D y menú espacial legible/operable. No sustituir la escena XR por una imagen de fondo 2D.
- Menú: `Iniciar El Encuentro`, idioma ES/EN, subtítulos y salida; selección con manos y alternativa con controladores, a verificar físicamente.
- Recorrido de obra según documento maestro vigente: **El Encuentro → OBSIDIAN breve → Cosmo Fungi (60 segundos) → cierre**. La modalidad solo funciona completa y no espera un segundo visor; multiusuario queda opcional.
- Tres entidades abstractas con autonomía propia: Coral (rosa terracota), Jade (verde salvia/oliva) y Nácar (perla/malva/lavanda). Obsidian es solo transición puntual, no protagonista.
- Asegurar contraste del menú y subtítulos aun cuando la atmósfera sea oscura.

Referencias: documento maestro V6 y anexos V7/V8 en Drive  
https://docs.google.com/document/d/1drkUh06vyDgF3v9kJr7q1daN4ECvwzoPl8ehNJRBnWw/edit  
Plan de implementación detallado: [BRIEF.md](./BRIEF.md).

## 5. Procedimiento de desarrollo con Codex + GitHub MCP

1. Leer esta bitácora y `BRIEF.md` antes de intervenir.
2. Leer `autopoiesis-quest-hands/index.html` y `autopoiesis-menu/index.html` en la rama `autopoiesis-xr-bootstrap`. No asumir que los archivos de `main` tienen el mismo contenido.
3. Crear componentes nuevos **solo** en `autopoiesis-landing-vr/`, en commits pequeños; evitar editar las pruebas históricas.
4. Probar landing en navegador normal y después en Meta Quest Browser. Para VR comprobar secuencialmente **ENTRAR → skybox → objeto(s) 3D → ambas manos → menú → selección → salir**.
5. Separar estrictamente lo que está comprobado en código de lo que el usuario confirma físicamente en Quest 3.
6. Registrar cada prueba en la tabla de abajo: versión/commit, URL, dispositivo, resultado VR, manos, menú, observaciones y acción siguiente.
7. No modificar Atmosphere XR ni fusionar a `main` sin aprobación expresa.

## 6. Estado actual de validación

| Elemento | Estado | Evidencia |
|---|---|---|
| Hito 01: entrada en VR, esfera turquesa y manos | **Confirmado anteriormente por el usuario en Quest 3** | URL base `autopoiesis-quest-hands/` |
| Menú HTML original | **Código leído en GitHub** | `autopoiesis-menu/index.html` |
| OBSIDIAN: proximidad/contacto | **Pendiente de validación física** | `autopoiesis-obsidian/index.html` |
| Skybox y menú espacial del nuevo landing | **Planificado, no implementado en esta bitácora** | `BRIEF.md` |
| Paridad XR Blocks en Quest | **No confirmada** | pruebas previas fallidas |

## 7. Entradas futuras de pruebas (plantilla)

### [fecha] · [nombre de versión / commit]
- URL:
- Dispositivo / navegador:
- ¿Entró a immersive-vr?:
- ¿Skybox visible y sin costuras?:
- ¿Objeto(s) tridimensional(es)?:
- ¿Dos manos visibles?:
- ¿Menú legible y operable?:
- ¿Salida y retorno correctos?:
- Problemas encontrados:
- Próximo cambio y commit:

---
**Regla permanente:** si una versión falla, volver a la URL base VR + manos, no descartarla ni empezar de cero.


### 3 dic 2026 · Primer candidato de landing + vestíbulo VR
- Archivo nuevo: `autopoiesis-landing-vr/index.html`.
- Commit de creación: `83a583e2da2f35b5adf1b0006914cfa34cc4a6b8`.
- Corrección de posición espacial / gesto pinch: `54b9ecd2788841789240b5d1f5254ac080c38441`.
- Landing HTML: COSMO FUNGI, bajada del guion, idioma ES/EN, subtítulos ON/OFF, Sobre la obra y vínculo al laboratorio.
- Quest VR: patrón de `requestSession('immersive-vr')` basado en la prueba original; manos mediante `XRHandModelFactory`; skybox procedural abisal, elementos 3D ambientales, menú espacial en geometría con CanvasTexture y objeto sensible a proximidad/contacto.
- Interacción de menú: selección por rayo de controlador o gesto de pinza con dedos; todavía pendiente de evaluación real en Quest.
- Estado de implementación: código creado y verificado por lectura en rama `autopoiesis-xr-bootstrap`.
- Estado de despliegue: **pendiente de confirmar qué rama publica GitHub Pages; no afirmar disponibilidad de la URL final**.
- Estado de hardware: **sin prueba física de este nuevo candidato**. No confundir con el Hito 01 que sí fue comprobado previamente.
- Próximo paso: comprobar despliegue sin alterar `main`, probar entrada VR/skybox/manos/menú en Quest y ajustar según resultado.


### 3 dic 2026 · Protocolo de continuidad entre ChatGPT y Codex MCP
- Se creó [CONTINUIDAD.md](./CONTINUIDAD.md) como **punto de entrada obligatorio para chats nuevos, teléfono, Chrome y Codex CLI con GitHub MCP**.
- Cada sesión debe leer la rama y el último commit antes de actuar, distinguir código guardado/despliegue/prueba Quest y cerrar con un registro de resultados en esta bitácora.
- El usuario continuará el vibe coding en una conversación nueva; **el cambio de chat no constituye cambio de estado del código**.
- No se modificó ningún archivo de experiencia VR al registrar este protocolo.

### 3 dic 2026 · Ajuste visual del vestíbulo

- Ricardo confirmó que el candidato abría y funcionaba en Quest. Reportó que la apariencia necesitaba mejoras. Queda por confirmar el resultado de cada control en visor.
- En el commit `bfb837226a8491e0bb64a8dd64bc0905e3635297` se refinó el skybox abisal, se sustituyeron las formas genéricas por volúmenes orgánico-minerales y se aumentó el contraste del menú espacial. La indicación de selección ahora menciona la pinza. El circuito WebXR y la base histórica se conservaron.
- Pendiente verificar que GitHub Pages sirva este ajuste y evaluar el resultado visual en Quest 3.

### 3 dic 2026 · Primera escena inmersiva de El Encuentro

- Escena guardada en `776efb8714e714d4c140670e6fa1b85b6a32fc61`, a partir del documento maestro y el storyboard de Drive. Coral tiene pliegues terracota, Jade tiene cuerpos salvia entrelazados y Nácar tiene capas perladas. Los tres volúmenes poseen aperturas y ritmos autónomos. Al iniciar El Encuentro, la luz los revela gradualmente y los controles quedan abajo.
- Se conserva la sesión WebXR, el seguimiento de manos y la portada. Verificada la sintaxis del módulo y su contenido en GitHub. Pendientes la publicación de esta revisión y la evaluación física de luz, escala, lectura y rendimiento en Quest 3.

### 3 dic 2026 · Acabado de dirección de arte

- En `bf52ca463b5e0ba24b8d574a68ff4a0dc806e404` se refinó la lectura de los estratos minerales, el contraste tipográfico, la iluminación gradual de El Encuentro y el fundido de subtítulos. Se reutilizan dos luces de escena para esa transición.
- Sintaxis del módulo verificada. La valoración de acabado y fluidez sigue pendiente en Quest 3, con la revisión publicada.

### 3 dic 2026 · Rediseño de menú y siluetas del vestíbulo

- En `64522051a9d56e1d24e5194adb200116faff6571` el menú pasa a tipografía suspendida, una acción principal y controles secundarios en línea. Coral, Jade y Nácar se componen de grupos de cavidades, planos y capas con siluetas diferenciadas según la guía escrita del storyboard. Las capas se agrupan por entidad para limitar las llamadas de dibujo.
- Verificada la sintaxis. Pendiente comprobar la revisión publicada y evaluar fidelidad, lectura y estabilidad en Quest 3.

### 3 dic 2026 · Referentes y acabado espacial

- Referentes de dirección: Evolver y We Live in an Ocean of Air (Marshmallow Laser Feast), Meandering River (onformative). Referentes técnicos: tipografía e interfaz espacial de Meta Horizon OS y materiales estándar de Three.js. La guía de color y morfología de Cosmo Fungi sigue en Drive.
- En `336aeb7f5ceaaca1cefe273f95c6a5639318e82b`: Instrument Serif para el título, DM Sans para controles, filtrado tipográfico y realce al apuntar con mano o controlador. Reflejos ambientales estáticos en los minerales e iridiscencia limitada a Nácar. Sintaxis verificada. Pendientes publicación y prueba estereoscópica en Quest 3.

### 3 dic 2026 · Composición del vestíbulo

- La URL pública fue comprobada con la revisión anterior, que Ricardo percibió demasiado similar a la previa. En `cbbe2c78e1216f8e1a74803ea6f9ddf12cfed827`, el título pasa arriba y los controles abajo para liberar el centro a la tríada. La luz de entrada ya muestra la materialidad de las piezas antes de El Encuentro. La interacción cercana queda abajo a la derecha.
- Sintaxis verificada. Pendiente confirmar publicación y presentación en Quest 3.

### 3 dic 2026 · Pase de arte de El Encuentro

- Revisión visible `encuentro-15s-r1`, commit `dc74c73d3c554d6c3475a2b8ae381330a3e909a0`. Pase de 15 s con Nácar como foco gradual. Se construyó una malla propia de siete láminas, con estrías y color por vértice. El parámetro `?nacre=baseline` abre la silueta anterior para una comparación en la misma escena. La malla nueva es procedural; la variante GLB sigue pendiente.
- La consola publica mediana y p95 de intervalos entre cuadros al completar el pase. La lectura es de entrega de cuadros, sin atribuir tiempos a CPU o GPU. Pendiente confirmar la revisión pública y evaluar en Meta Quest 3.

### 3 dic 2026 · Flujo Blender → GLB → WebXR

- Revisión visible `encuentro-nacar-glb-r2`. Nácar se exportó desde Blender con estratos de espesor real, color por vértice y capa satinada. Se integró con GLTFLoader y se conserva la pieza procedural de r1 para A/B con `?nacre=baseline` y como respaldo de carga.
- El generador y el proceso están en [PRODUCCION_3D.md](./PRODUCCION_3D.md). Validada la estructura GLB y la sintaxis JS. Pendientes despliegue y prueba de lectura y rendimiento en Quest 3.

### 3 dic 2026 · Prueba de membranas conectadas

- Revisión `encuentro-membranas-r3`. Tras revisar las imágenes «Ecosistema biológico iridiscente del vacío» y «Storyboard cósmico de Cosmo Fungi», El Encuentro pasa a tres superficies superpuestas con aperturas reales, filamentos y bordes iridiscentes. El vestíbulo conserva los modelos anteriores y `?nacre=baseline` mantiene la vista comparativa.
- Verificadas sintaxis, posiciones finitas e índices de las tres mallas. Pendiente comprobar revisión pública, composición estereoscópica, orden de transparencias y fluidez en Quest 3.

### 3 dic 2026 · Landing abisal como primera vista

- Revisión `landing-abismo-r5` (`d76b6b09c8cbe5c1c0b0bd0b4e1c4c46a75ac331`). La portada usa tipografía editorial y la misma escena 3D como fondo cuando hay WebGL. El campo de membranas es visible apenas se entra a VR. El usuario pidió centrar la revisión en el landing y posponer la prueba del botón El Encuentro.
- Sintaxis del módulo verificada. Pendiente confirmar publicación y valorar composición en visor.

### 4 dic 2026 · Nitidez y materialidad de las membranas

- Revisión `landing-materia-r6` (`c31216931c3c2ac1329b8dee3e0c324460cdd3e8`). Aberturas recortadas con un campo continuo y suavizado por píxel. Filamentos de varias escalas, relieve en las normales y respuesta satinada e iridiscente al ángulo. Se atenúa el microdetalle por huella de píxel para controlar el parpadeo. La escena sigue visible desde el landing inmersivo.
- JavaScript verificado. Vertex y fragment shader compilados y enlazados en GLES 3 con preámbulo equivalente. Pendiente confirmar publicación y medir calidad estereoscópica y tiempos de cuadro en Quest 3.

### 4 dic 2026 · Cierre de sesión: textura de membrana

- Revisión `landing-iridiscencia-r7` (`cce2865d29b1747c5bd5aef59e61de6d981f02b4`). El shader combina filamentos, un velo y acumulaciones nacaradas mediante un mapa celular irregular de 256 × 256 generado una vez localmente, con mipmaps. Ese mapa modula espesor aparente y relieve para acercar la materia a la imagen maestra del storyboard.
- Sintaxis JS y generación reproducible de los tres canales verificadas. Queda comprobar publicación, textura estereoscópica y fluidez en Quest 3. Se cierra el trabajo de esta sesión con el landing como punto de continuidad.

### 4 dic 2026 · Cierre visual de Autopoesis

- Revisión `landing-autopoesis-r8` (`a37f28c776a9756fcd64fb0304644c8f9d09b598`). Título Autopoesis en web y VR. Cuatro cintas translúcidas y 480 partículas pequeñas comparten la composición de membranas con textura iridiscente. Todo es visible desde la entrada a VR. Las partículas se agrupan en una sola geometría y usan movimiento calculado en GPU.
- Se verificó la sintaxis del módulo. Pendiente confirmar revisión pública y valoración física de profundidad y fluidez en Quest 3.

### 4 dic 2026 · Composición envolvente

- Revisión `landing-autopoesis-360-r9` (`4dc2e0b4fdf1a510174f2ec96f368406a28de921`). Cuatro zonas de materia ancladas al mundo. Acceso frontal de baja densidad, dos flancos con cavidades y un sector posterior de Nácar. Las cintas son más estrechas y menos opacas. Se amplía la distribución de partículas a 360° dejando un corredor frente al menú.
- Se incorpora [Line2 y LineMaterial](https://threejs.org/docs/pages/LineMaterial.html) de la misma versión de Three.js para hebras con ancho en metros. [Troika](https://protectwise.github.io/troika/troika-three-text/) se considera para evaluar texto SDF en una prueba separada. [XR Blocks](https://xrblocks.github.io/docs/) permite prototipar interacción, pinza y simulador; la versión pública conserva la sesión WebXR validada en Quest.
- Sintaxis verificada. Pendiente comprobar publicación y revisar continuidad espacial, lectura de los materiales y fluidez al girar en Quest 3.
