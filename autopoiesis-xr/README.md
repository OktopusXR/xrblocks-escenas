# AUTOPOIESIS XR — COSMO FUNGI
## Hito 01: XR Blocks en Meta Quest 3

**Estado:** Código inicial subido a GitHub, **todavía no probado físicamente en Meta Quest 3**.

Esta carpeta es un prototipo aislado dentro de la rama `autopoiesis-xr-bootstrap` del repositorio `OktopusXR/xrblocks-escenas`. La rama `main` y el proyecto Atmosphere XR no fueron modificados.

### Objetivo inmediato
Validar que `xb.init()` crea un ciclo WebXR inmersivo real en Quest Browser sin redirigir a `quest.js` ni instanciar otro `THREE.WebGLRenderer`.

### Referencia auditada
- Atmosphere: `OktopusXR/atmosphere-xr./xrblocks-v2/main.js` usa `xb.Script`, `xb.Options` y `xb.init()`.
- `xrblocks-v2/index.html` redirige Quest hacia `quest.html`; esa segunda ruta usa Three.js/WebXR directo. **No copiar esa redirección**.
- Import map identificado en el proyecto: `three@0.186.0` y `google/xrblocks@build`. El último enlace no está fijado a un commit SHA; fijarlo una vez validado.

### Ejecutar
Publicar esta carpeta en HTTPS (por ejemplo GitHub Pages sobre la rama de trabajo u otro host estático autorizado). Abrir la URL desde Quest Browser y activar la entrada inmersiva nativa de XR Blocks. El navegador puede exigir gesto explícito de usuario para entrar en VR.

### Checklist real de Quest
1. Confirmar que carga el módulo `xrblocks` sin errores de red/CORS.
2. Confirmar ejecución de `xb.init()` y aparición de la escultura oscura.
3. Confirmar que se ofrece control de entrada VR en Quest Browser.
4. Entrar a `immersive-vr`, mirar alrededor y observar el objeto tridimensional.
5. Verificar seguimiento de orientación y control de salir de XR.
6. Registrar errores, FPS y dispositivo/navegador. No afirmar compatibilidad hasta completar esta prueba.

### Próximos hitos
1. OBSIDIAN individual: encuentro, aproximación, liberación **simbólica**, apertura, READY.
2. Coral/Jade/Nácar: morfologías no figurativas orgánico-minerales, procesos autónomos.
3. Cinco fases colectivas (60s): Presencia, Organización, Transformación, Resonancia, Continuidad.
4. Sala compartida y smartphone: todos READY antes del inicio programado; dos Quest.
5. Voz ES/EN, accesibilidad, FPS y QA.

### Filosofía
Interpretación artística de la autopoiesis de Maturana y Varela: autonomía de los sistemas, continuidad de organización, acoplamiento estructural, observador no central. El cristal no otorga vida ni realiza purificación terapéutica.


## Plan V6 — narrativa audiovisual desde el comienzo
- Estructura vigente: prólogo **EL ENCUENTRO** → transición breve **OBSIDIAN** → **COSMO FUNGI** (cinco fases, 60 s). **Solo-first**: la obra individual debe funcionar completamente con un Quest; multiusuario es ampliación opcional, nunca bloqueante.
- **Subtítulos desde el primer prototipo narrativo**: crear un sistema reutilizable de cues/segmentos temporizados por escena, no textos incrustados en mallas ni dependientes de archivos de voz. Idiomas ES/EN con fallback, posibilidad de mostrar/ocultar y contraste/posición adecuados al visor.
- **Narración más adelante**: mantener cada cue con ID, texto, tiempo de entrada/salida y un identificador de audio opcional; no condicionar transiciones ni duración a disponer de voz grabada.
- **Diseño sonoro posterior en toda la experiencia**: reservar eventos y buses/canales para atmósferas, transiciones, entidades, interacción y narración. El silencio actual es provisional; el sistema debe operar sin assets de audio.
- Integrar desde la arquitectura un **NarrativeTimeline** que entregue cues a **SubtitleOverlay** y, cuando existan archivos, a **VoiceTrack** y **Soundscape** mediante interfaces independientes. Evitar temporizadores duplicados y mantener el reloj común de 60 s.
- Durante EL ENCUENTRO, subtítulos breves y contemplativos; OBSIDIAN no monopoliza narración ni duración; en COSMO FUNGI los textos se alinean con Presencia, Organización, Transformación, Resonancia y Continuidad.
- Primera entrega: overlay legible en desktop/Quest con 2–3 cues ES/EN de prueba; el contenido final de locución y su grabación vendrán después. Mantener modo sin audio completo.


## Landing V6 — primera pantalla implementada
Archivo `landing.html`, independiente del gate `index.html`. El landing contiene identidad Cosmo Fungi, opciones ES/EN, preferencia de subtítulos (guardada en sessionStorage), sinopsis, aviso de compatibilidad WebXR y botón que abre el gate XR Blocks. El CTA dice explícitamente **PROBAR XR BLOCKS** porque la obra narrativa todavía no está implementada; no presenta un producto terminado. El motivo gráfico CSS es un estudio de interfaz, NO sustituye el arte conceptual aprobado de las entidades.
**Pendiente de verificación en Quest**: soporte, apariencia y entrada real a VR; el gate no ha sido probado físicamente. El gate aún no consume la preferencia de subtítulos del landing: integrarla cuando se implemente SubtitleOverlay. No afirmar que los subtítulos ya funcionan dentro de XR.
Flujo objetivo documentado: landing → preflight → El Encuentro → OBSIDIAN (transición breve) → Cosmo Fungi 60 s → cierre/regreso. Multiusuario oculto hasta que haya implementación real.
Documento maestro V6 consolidado: https://docs.google.com/document/d/1drkUh06vyDgF3v9kJr7q1daN4ECvwzoPl8ehNJRBnWw/edit


## Simulador móvil V1 — flujo visual de producción
Archivo: `mobile-preview.html` en esta rama. Sirve para revisar en un smartphone la secuencia LANDING → EL ENCUENTRO (13 s tentativos) → OBSIDIAN (5 s tentativos) → COSMO FUNGI (60 s) → CIERRE. Tiene subtítulos de borrador ES/EN, botones de avance/regreso, barra de progreso y toque de resonancia ilustrativo; usa solamente HTML/CSS/JS 2D y NO representa XR inmersivo, materiales definitivos, audio ni red.
Enlace de vista HTTPS de desarrollo (servicio tercero sin garantía formal de disponibilidad): https://raw.githack.com/OktopusXR/xrblocks-escenas/autopoiesis-xr-bootstrap/autopoiesis-xr/mobile-preview.html
El landing incluye un enlace directo al simulador. El texto del landing y los cues son provisionales y deben ser validados artísticamente. La experiencia XR Blocks real permanece en `index.html` como gate técnico, pendiente de prueba física en Quest.
