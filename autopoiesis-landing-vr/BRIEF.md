# AUTOPOIESIS XR — Landing + vestíbulo inmersivo / Brief de implementación

**Bitácora de continuidad obligatoria:** [BITACORA.md](./BITACORA.md) — identifica la URL base VR+manos ya probada y el menú original. Leer antes de modificar código.

Estado: especificación de producción; NO es una validación en Quest ni una modificación de los prototipos existentes.
Fuente de verdad: documento maestro V6 con apéndices V7/V8 (Google Drive: https://docs.google.com/document/d/1drkUh06vyDgF3v9kJr7q1daN4ECvwzoPl8ehNJRBnWw/edit).
Referencias: storyboard técnico https://docs.google.com/document/d/1n7gcK9UtcXXai37e3u2qtpAveV0yikfAl1pXXOEKdaU/edit ; guion ES/EN https://docs.google.com/document/d/1amoP_viyKOqNqGlc576wPvT-uiErMvR4wCzw2X2WvyY/edit ; referencia visual https://docs.google.com/presentation/d/1MTpWC_RNlscfHDp1iEa-Iaq6iAFwUXKO242oMRaZ1xc/edit.

## Objetivo de esta entrega

Crear un candidato nuevo y aislado `autopoiesis-landing-vr/`: landing HTML responsive y, al presionar el botón con gesto de usuario en Meta Quest Browser, sesión immersive-vr que revele un vestíbulo espacial con fondo abisal, skybox artístico suave, manos visibles y menú 3D manejable. La entrada a la obra lleva primero a EL ENCUENTRO; OBSIDIAN es una transición corta posterior; Cosmo Fungi es la obra principal de 60 segundos. En esta entrega NO se exige implementar la obra completa ni multiusuario.

## Política de preservación y compatibilidad

1. NO tocar `main`, Atmosphere XR, `autopoiesis-menu/index.html`, `autopoiesis-quest-hands/index.html` ni `autopoiesis-obsidian/index.html`. Una vez estabilizado el candidato, migrar con revisión.
2. Tomar de `autopoiesis-quest-hands/index.html` la inicialización probada en Quest 3: Three.js v0.186.0, `THREE.WebGLRenderer`, `renderer.xr.enabled`, `navigator.xr.requestSession('immersive-vr', {optionalFeatures:['local-floor','hand-tracking']})` ejecutado durante gesto de usuario, `renderer.xr.setSession(session)`, `XRHandModelFactory` y `renderer.xr.getHand`. Mantener una sola escena, un renderer y una sesión.
3. La meta XR Blocks-first permanece documentada, pero en Quest solo WebXR nativo + manos fue validado por el usuario. La equivalencia de XR Blocks es futura y requiere pruebas separadas. No reemplazar la ruta operativa por una no validada.
4. Publicar inicialmente como nueva carpeta/ruta en la rama `autopoiesis-xr-bootstrap`, sin alterar las rutas actuales.

## Landing HTML (antes de VR)

- Pantalla liviana, accesible, útil en desktop, teléfono y Quest Browser, sin falsa vista 360.
- Identidad: kicker `AUTOPOIESIS XR`; título principal `COSMO FUNGI`; línea provisional `Un universo que existe antes de nuestra mirada.`; firma Oktopus Art Studio.
- Idiomas ES / EN y subtítulos ON / OFF (ON predeterminado); guardar preferencias en sessionStorage, si está disponible, con fallback en memoria.
- Botón `ENTRAR A LA EXPERIENCIA` solo si WebXR immersive-vr está soportado; la petición de sesión inicia directamente en su evento de clic. Mensaje claro si falta soporte; enlace hacia laboratorio `../autopoiesis-menu/` para comparar versiones y enlace `SOBRE LA OBRA` con sinopsis breve.
- No activar audio automáticamente ni mostrar multijugador como función disponible.

## Vestíbulo espacial de VR (primer módulo)

- Experiencia contemplativa y segura en espacio abisal sin suelo/horizonte realistas; observador a altura de pie o sentado, sin locomoción artificial.
- Skybox 360 *abstracto* sin estrellas, galaxias, planetas, hongos figurativos, paisajes, neón o imágenes 2D que aparenten objetos volumétricos. Opción de partida: gran esfera invertida con textura equirectangular de gradientes carbón/oliva/malva, estratificaciones difusas y veladuras de bajo contraste; ocultar las costuras y evitar objetos duplicados en el horizonte. Alternativa reproducible: shader ligero que varíe color en la esfera por dirección normal y ruido procedural de baja frecuencia. El skybox solo crea atmósfera lejana: el volumen y la profundidad provienen de 2-3 formas escultóricas reales y separadas en 3D.
- Identidad visual sin convertir OBSIDIAN en protagonista: sugerencias orgánico-minerales sutiles inspiradas en Coral, Jade y Nácar, asimétricas y con movimiento autónomo lento, detrás del menú y sin bloquear lectura.
- Manos: reutilizar `XRHandModelFactory` (preferir representación visible de articulaciones/spheres que ya fue observada en Quest). Para interacción: rayos de controladores y puntero articulación índice, o proximidad al botón con gesto pinch validable. Proveer alternativa accesible de activación por controlador y contemplación (temporizador/foco) si no se detectan manos; no exigir un gesto complejo.
- Menú VR como geometría Three.js real, situado confortablemente a ~1.5–2 m frente al usuario, en espacio de vista, sin interfaz HTML plana renderizada como falsa inmersión. Opciones reales: `INICIAR EL ENCUENTRO` (inicialmente enlazará con estado/previsualización de prólogo), `IDIOMA ES/EN`, `SUBTÍTULOS ON/OFF`, `SALIR DE VR`. Evitar tarjetas de hitos de laboratorio dentro del menú de obra; acceso a laboratorio solo fuera de VR.
- Texto legible estereoscópicamente: usar CanvasTexture para paneles/texto sobre planos 3D, correctamente orientados, con contraste alto y tamaño moderado. Solo texto/menú usa textura de canvas, no el mundo 3D.
- Subtítulos de prueba ES/EN (datos editables): ENCOUNTER_01: `Este mundo ya estaba aquí.` / `This world was already here.`; ENCOUNTER_02: `Su existencia no depende de nuestra mirada.` / `Its existence does not depend on our gaze.`. No se requieren voces/grabaciones.
- Salida: `session.end()` → vuelve al landing sin perder idioma y preferencias, maneja interrupción/cancelación/reanudación y no abre una segunda sesión paralela.

## Paleta aprobada

Carbón abisal #0D1114 (fondo), rosa calcáreo #D9A79A, durazno orgánico #C98D72, salvia #7E9A7A, oliva #5E7863, perla #D8D5CF, malva #A58FA8, lavanda #C7B8D9, ámbar tenue #D7A25C.
Coral: terracota/rosa, costras y cavidades; Jade: salvia/oliva, estructura compacta; Nácar: perla/malva/lavanda, estratos irregulares. OBSIDIAN: mineral negro con pulso ámbar breve al llegar después del Encuentro. No utilizar azules/cian neón como identidad final por el hecho de que el prototipo probado era turquesa.

## Comportamiento y arquitectura

- Estados UI: LANDING → PREFLIGHT → ENTERING_XR → VR_MENU → ENCOUNTER → OBSIDIAN → COSMO_FUNGI → END; ERROR retorna a LANDING. En este primer candidato basta implementar hasta VR_MENU y un placeholder honesto para ENCOUNTER, o una primera escena de prueba claramente identificada.
- Módulos sugeridos: `app.js`, `world.js`, `xr-menu.js`, `hand-input.js`, `localization.js`, `narrative-cues.js`, `styles.css`. Evitar separarlos artificialmente si el prototipo aún es pequeño.
- Priorizar optimización Quest 3: sin bloom, raymarching, niebla volumétrica compleja ni transparencias superpuestas costosas; limitar draw calls, textura skybox comprimida, evitar re-generar geometría y materiales por frame; medir FPS y degradar calidad opcionalmente.
- Una única implementación local SOLO, sin red, sin READY colectivo, sin panel smartphone ni requerir segundo Quest. La extensión multiusuario se reserva para después.

## Criterios de aceptación

1. Mismo enlace carga landing HTML en teléfono/PC y Quest Browser; idioma/subtítulos cambian realmente.
2. Quest 3: botón inicia VR por interacción explícita; escena estereoscópica 6DoF, skybox sin costuras visibles, manos visibles cuando tracking esté activado.
3. Menú en espacio VR estable, legible y seleccionable; entrada a El Encuentro distinguible de la mera prueba de laboratorio.
4. Salir retorna al landing, sin audio automático ni errores opacos; preferencias conservadas.
5. VR y manos ya validados del prototipo histórico permanecen intactos.
6. Registrar verificación en código por separado de la verificación real en hardware; no declarar compatibilidad del nuevo candidato sin prueba en Quest 3.
7. Mantener un commit por entrega de comportamiento verificable.

## Estado

Esta especificación recoge decisiones del documento maestro y agrega propuestas de implementación para skybox y menú VR. El diseño de ese skybox, la distancia del menú y el modelo de interacción son PROPUESTAS, no decisiones artísticas aprobadas ni funciones ya probadas.
