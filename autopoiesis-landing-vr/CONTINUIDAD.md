# AUTOPOIESIS XR — CONTINUIDAD ENTRE SESIONES

**Archivo de entrada para un chat nuevo, ChatGPT móvil, Chrome en Windows o Codex CLI + GitHub MCP.**
**Última actualización de este registro: 3 diciembre 2026.**
**Repositorio:** https://github.com/OktopusXR/xrblocks-escenas
**Rama de desarrollo:** `autopoiesis-xr-bootstrap`.

> **Regla:** los chats son espacios de conversación, NO son la fuente de verdad. El estado verificado del proyecto se obtiene leyendo la rama en GitHub y la bitácora. Nunca asumir que el último mensaje del chat refleja los commits actuales.

## Archivos que leer siempre (en orden)

1. [CONTINUIDAD.md](./CONTINUIDAD.md) — arranque rápido, protocolo de traspaso y siguiente acción.
2. [BITACORA.md](./BITACORA.md) — historial de hitos, pruebas, commits y resultados reales en hardware.
3. [BRIEF.md](./BRIEF.md) — concepto, paleta, experiencia y criterios de aceptación.
4. [index.html](./index.html) — implementación actual del candidato a landing + vestíbulo VR.
5. `../autopoiesis-quest-hands/index.html` — **baseline Quest 3 validada por el usuario**, no modificar.

Documentación de dirección maestra: https://docs.google.com/document/d/1drkUh06vyDgF3v9kJr7q1daN4ECvwzoPl8ehNJRBnWw/edit . Sus actualizaciones V7/V8 prevalecen para preservar la ruta VR probada.
Guion y storyboard siguen en la carpeta original de Google Drive: https://drive.google.com/drive/folders/1ussnDPqlf-Ee4XyDT8tFGTLcYicsNOVv

## Estado en el último punto de control

- **Ya confirmado anteriormente en Quest 3:** la ruta `autopoiesis-quest-hands/` permite entrar en VR, ver el objeto turquesa y visualizar ambas manos. Ese éxito corresponde a Three.js + WebXR nativo, NO demuestra paridad de XR Blocks.
- **Menú original:** `autopoiesis-menu/`, acceso al laboratorio; conservarlo.
- **Nuevo candidato creado:** `autopoiesis-landing-vr/index.html` contiene portada COSMO FUNGI, bajada, ES/EN, subtítulos, entrada WebXR, skybox procedural en esfera invertida, tres formas 3D ambientales, manos, menú espacial y escultura reactiva por proximidad. Los controles se plantearon para pinza de mano y rayos de controladores.
- **Estado de validación del candidato:** solo código en GitHub. No se verificó aquí el despliegue HTTP de esta ruta ni su funcionamiento físico en Meta Quest 3. No etiquetar como terminado.
- **Commits del candidato:** creación `83a583e2da2f35b5adf1b0006914cfa34cc4a6b8`; ajuste de posicionamiento y pinza `54b9ecd2788841789240b5d1f5254ac080c38441`. Consultar siempre HEAD de la rama antes de trabajar: estos no tienen que ser los últimos commits.
- **Alcance de obra:** El Encuentro → OBSIDIAN breve → COSMO FUNGI 60 s. Modo SOLO es MVP; multiusuario opcional. La transición OBSIDIAN no debe dominar el landing. Paleta en BRIEF.md.
- **Pendiente inmediato:** verificar la rama que publica GitHub Pages y probar en Quest 3 el candidato: entrada VR → skybox → manos → menú espacial → interacción objeto → salida. Corregir problemas manteniendo intacta la base funcional.

## Producción de esculturas

La revisión `encuentro-nacar-glb-r2` incorpora Nácar desde Blender con GLTFLoader. El procedimiento para repetir y comparar el trabajo con Coral y Jade está en [PRODUCCION_3D.md](./PRODUCCION_3D.md). La primera prueba pendiente es confirmar la revisión publicada, comparar Nácar contra `?nacre=baseline` y registrar el resultado en Quest 3.

## Operación entre dispositivos / entornos

### ChatGPT en app móvil o Chrome
- Abrir conversación nueva e indicar explícitamente el repositorio, la rama y la ruta `autopoiesis-landing-vr/CONTINUIDAD.md`.
- Pedir que lea GitHub *antes* de implementar; los chats no transmiten automáticamente todos sus cambios recientes entre conversaciones.
- Reutilizar el mismo chat desde otro dispositivo cuando convenga conservar el diálogo exacto.
- Si se abre una conversación distinta, dar este archivo como punto de partida y pedir que revise `BITACORA.md`, `BRIEF.md` y último commit.
- No introducir tokens personales de GitHub en el chat.

### Codex CLI con GitHub MCP
- Usar GitHub MCP para leer/editar el repositorio remoto, sin clonar manualmente si ese es el flujo elegido.
- Revisar la rama y último SHA, luego estos documentos; no confiar en que Codex conoce los mensajes del chat.
- Antes de escribir, volver a leer el SHA del archivo. Usar commits atómicos, en la rama `autopoiesis-xr-bootstrap`, y verificar la respuesta de GitHub. Si otro agente ha modificado la ruta, reconciliar y **no sobreescribir**.
- No modificar `main`, Atmosphere XR ni `autopoiesis-quest-hands/` sin aprobación expresa.
- El enlace Pages refleja la rama configurada en GitHub Pages, que puede no ser la rama editada. Comprobar publicación antes de afirmar que una actualización es visible.

## Protocolo breve al terminar cualquier sesión

**Registrar un punto de control en BITACORA.md**:

- Fecha, sesión (ChatGPT móvil / Chrome / Codex MCP).
- Rama + SHA de commit final + rutas modificadas.
- Qué se implementó y qué permanece pendiente.
- URL exacta probada, dispositivo y resultado observable.
- Próxima tarea única y criterio de aceptación.
- Distinguir: **código leído**, **commit confirmado**, **Pages accesible**, **probado en Quest**. No confundir estados.

Actualizar también el apartado **Estado en el último punto de control** de este archivo cuando cambie de fase. Al iniciar otro chat, no recuperar el estado a partir de memoria si GitHub está disponible: leer la fuente actual.

## Mensaje listo para una conversación nueva

«Continuemos el vibe coding de **Autopoiesis XR — Cosmo Fungi**. Trabajaremos directamente en GitHub `OktopusXR/xrblocks-escenas`, rama `autopoiesis-xr-bootstrap`. Antes de hacer cambios, lee `autopoiesis-landing-vr/CONTINUIDAD.md`, `BITACORA.md`, `BRIEF.md` e `index.html`; confirma el último commit y el estado del despliegue. Conserva el prototipo `autopoiesis-quest-hands/` que funcionó en Meta Quest 3. Nuestro siguiente objetivo es validar y mejorar el landing inmersivo con título, bajada, skybox, manos, menú VR e interacción con una escultura. No hagas cambios en main ni Atmosphere. Documenta avances en BITACORA.md al terminar».
