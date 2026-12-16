# CamiloClip Blender 3D — skill para Claude

Skill de Claude Code (Windows) que convierte un guion de CamiloClip
(o solo la idea) en un video vertical 9:16
animado en Blender, estilo **mundo-diorama 3D de alta densidad
visual**: escenarios miniatura completos y poblados a hora dorada,
textura procedural en cada superficie (adoquín, ladrillo, tejas,
césped), detalle secundario en cada objeto (ventanas con marco,
toldos, faros, espejos, focos en las vallas), cientos de instancias
(bosque, multitud, props, hierba), cifras y datos como objetos del
mundo, Jose humano detallado parecido a él dentro de la escena con su
gorra roja, reloj y cadena de oro, cámara en vuelo continuo con
motion blur y profundidad de campo, cada acción en el segundo en que
la narración la dice, subtítulos en mayúsculas con la palabra clave
en amarillo, sonido a tiempo, voto A/B y tarjeta final CamiloClip.

Nada de low-poly pelado: la skill trae una lista de verificación de
calidad («si se ve low poly, está mal») que se pasa antes de entregar
la prueba.

## Requisitos en Windows

- Claude Code instalado.
- Blender 4.x (gratis, blender.org).
- ffmpeg en el PATH.
- Cuenta de ElevenLabs con su voz, para generar la narración
  automáticamente desde el guion (o su audio ya grabado, si lo adjunta).
- Una foto de Jose la primera vez, para construir su personaje humano
  parecido a él; se guarda y se reutiliza en todos los videos.
- Recomendado: tarjeta gráfica dedicada. Con este nivel de detalle el
  render tarda más que un low-poly simple; la skill siempre avisa el
  tiempo estimado y hace primero una prueba de 20 segundos.

## Instalación (una sola vez)

Pega este prompt en Claude Code:

```text
Instala esta skill en mi Claude Code: clona https://github.com/albercito/camiloclip-blender-3d y copia la carpeta en ~/.claude/skills/camiloclip-blender-3d (en Windows: %USERPROFILE%\.claude\skills\camiloclip-blender-3d). Verifica que Blender y ffmpeg estén instalados y dime solo «listo» o qué falta.
```

## Voz automática con ElevenLabs (una sola vez)

La skill genera tu voz sola desde el guion. Solo hay que conectar
ElevenLabs una vez:

1. Entra a elevenlabs.io → tu perfil → **API Keys** → crea una key.
2. En Windows, abre una terminal y pega (con tu key):
   `setx ELEVENLABS_API_KEY "tu-key"` — luego cierra y abre la terminal.
3. Lista tus voces: `python scripts/voz_elevenlabs.py --listar-voces`
   y guarda la tuya: `setx ELEVENLABS_VOICE_ID "el-id-de-tu-voz"`.

La key nunca se pega en el chat ni se sube a GitHub: queda guardada
solo en tu computadora. Si prefieres, también puedes adjuntar tu
audio ya grabado y la skill lo usa tal cual.

## Uso diario

1. Pega el guion (o la idea). La voz se genera sola con ElevenLabs.
   La primera vez adjunta también una foto tuya para que tu personaje
   se parezca a ti.
2. Prompt corto:

```text
Usa la skill camiloclip-blender-3d con este guion y genera mi voz con ElevenLabs. Haz primero la prueba de 20 segundos con todo el detalle y dime cuánto tardará el video completo.
```

3. Revisa la prueba. Si te gusta, dile «dale, renderiza todo».

El render es cuadro por cuadro y con este detalle tarda: por eso
siempre va primero la prueba de 20 segundos y el aviso de tiempo.

Antes de entregarte el video, la skill lo verifica todo: fotogramas
de cada escena, sincronía de la voz segundo a segundo, subtítulos
palabra por palabra, detalle (nada low-poly), tu personaje
consistente, audio a −14 LUFS sin cortes, voto A/B en voz alta y
tarjeta «CamiloClip» con la o. Si algo falla, lo corrige y vuelve a
renderizar esa parte antes de entregar.

## Un proyecto por video (ahorro de créditos)

Cada video terminado y aceptado cierra ese proyecto. El video
siguiente se hace en otro lugar: carpeta nueva y conversación nueva
en Claude. No sigas haciendo videos en la misma ventana larga.

**Por qué ahorra:** en una ventana larga, cada mensaje que mandas
reenvía toda la conversación anterior (los guiones, planes y errores
de los videos viejos) y eso gasta créditos en cada mensaje. En una
ventana limpia, Claude solo carga la skill y tu guion nuevo: el
mismo trabajo por mucho menos.

Así funciona:

1. **Cada video tiene su carpeta**, con todo lo suyo adentro:
   `proyectos/AAAA-MM-DD-nombre-del-video/` (guion, voz, escenas,
   renders y el video final). Nunca se mezclan videos en una carpeta.
2. **Cuando aceptas el video** («así está bien»), el proyecto se
   marca terminado: queda guardado un resumen corto (guion, voto y
   ajustes que funcionaron) y esa conversación se cierra. No se
   sigue trabajando ahí.
3. **Para el próximo video, abre una conversación NUEVA** en Claude
   Code y pega este prompt, listo para copiar:

```text
Usa la skill camiloclip-blender-3d para un video NUEVO. Crea una carpeta nueva en proyectos/ con la fecha de hoy y el nombre del video, trabaja solo ahí y no toques los proyectos anteriores. Genera mi voz con ElevenLabs, haz primero la prueba de 20 segundos y dime cuánto tardará el video completo. Este es el guion: [pegar el guion]
```

4. **No pierdes nada al cambiar de ventana:** la skill ya instalada,
   tu personaje Jose guardado, tu voz de ElevenLabs configurada y
   los ajustes de render se reutilizan en cada proyecto sin rehacer
   nada.
5. **Si quieres un cambio en un video ya aceptado**, se abre ese
   proyecto puntual, se hace el cambio y se cierra otra vez. Esa
   ventana no se usa para el video siguiente.
