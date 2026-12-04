# Instrucciones para Codex — AUTOPOIESIS XR

Proyecto: Cosmo Fungi. Idioma de coordinación: español.

## Contrato técnico
- **XR Blocks** controla renderer, cámara y ciclo de vida WebXR mediante `xb.init()`. No crear un `THREE.WebGLRenderer` alternativo ni usar `navigator.xr.requestSession` fuera del framework.
- Se permite usar la instancia de Three.js importada por XR Blocks para geometrías y materiales compatibles.
- No copiar la redirección de Atmosphere `index.html` hacia `quest.html`.
- Trabajar solamente dentro de `autopoiesis-xr/` en la rama `autopoiesis-xr-bootstrap` hasta nueva indicación.
- Mantener `main` de `xrblocks-escenas` y `OktopusXR/atmosphere-xr.` intactos.
- Cualquier cambio a dependencias externas debe justificarse y verificarse. `@build` de XR Blocks no está fijado: registrar versión/commit antes de declarar reproducibilidad.

## Primera tarea
Conseguir entrada real en VR desde Meta Quest 3 usando XR Blocks. Probar carga, inicio, seguimiento de cabeza y salida. No declarar que está probado sin evidencia de ejecución en visor.

## Principios creativos
- Naturaleza especulativa más que humana. No figuración literal de hongos, micelio, raíces, flores o animales.
- OBSIDIAN es un umbral individual **obligatorio en la dramaturgia**, accesible sin requerir gesto manual complejo. Purificación simbólica, nunca terapéutica.
- El ecosistema existe y se reorganiza aunque no haya personas; no interpretar interacción como fabricación de vida.
- Coral, Jade y Nácar son identidades no figurativas distintas.
- Después de OBSIDIAN, cada cliente llega a READY; únicamente el operador puede iniciar la sesión común de 60s cuando todos estén listos.
- Narrativa principal: Presencia 0–10, Organización 10–25, Transformación 25–43, Resonancia 43–55, Continuidad 55–60.

## Entrega por hito
Explicar archivos modificados, comportamiento, método de prueba, lo que sí se verificó y lo que queda pendiente. Evitar cambios de arquitectura injustificados.


## Plan V6 — narrativa audiovisual desde el comienzo
- Estructura vigente: prólogo **EL ENCUENTRO** → transición breve **OBSIDIAN** → **COSMO FUNGI** (cinco fases, 60 s). **Solo-first**: la obra individual debe funcionar completamente con un Quest; multiusuario es ampliación opcional, nunca bloqueante.
- **Subtítulos desde el primer prototipo narrativo**: crear un sistema reutilizable de cues/segmentos temporizados por escena, no textos incrustados en mallas ni dependientes de archivos de voz. Idiomas ES/EN con fallback, posibilidad de mostrar/ocultar y contraste/posición adecuados al visor.
- **Narración más adelante**: mantener cada cue con ID, texto, tiempo de entrada/salida y un identificador de audio opcional; no condicionar transiciones ni duración a disponer de voz grabada.
- **Diseño sonoro posterior en toda la experiencia**: reservar eventos y buses/canales para atmósferas, transiciones, entidades, interacción y narración. El silencio actual es provisional; el sistema debe operar sin assets de audio.
- Integrar desde la arquitectura un **NarrativeTimeline** que entregue cues a **SubtitleOverlay** y, cuando existan archivos, a **VoiceTrack** y **Soundscape** mediante interfaces independientes. Evitar temporizadores duplicados y mantener el reloj común de 60 s.
- Durante EL ENCUENTRO, subtítulos breves y contemplativos; OBSIDIAN no monopoliza narración ni duración; en COSMO FUNGI los textos se alinean con Presencia, Organización, Transformación, Resonancia y Continuidad.
- Primera entrega: overlay legible en desktop/Quest con 2–3 cues ES/EN de prueba; el contenido final de locución y su grabación vendrán después. Mantener modo sin audio completo.
