# CamiloClip Blender 3D — skill para Claude

Skill de Claude Code (Windows) que convierte un guion de CamiloClip
(o solo la idea) + la voz grabada de Jose en un video vertical 9:16
animado en Blender, estilo **mundo-diorama 3D low-poly construido por
código**: escenarios miniatura completos a hora dorada, cámara en
vuelo continuo, cifras y datos como objetos del mundo (vallas,
letreros, multitudes que forman números), Jose humano parecido a él
dentro de la escena con su gorra roja, cada acción en el segundo en
que la narración la dice, subtítulos palabra por palabra con la
palabra clave en amarillo, sonido a tiempo, voto A/B y tarjeta final
CamiloClip.

## Requisitos en Windows

- Claude Code instalado.
- Blender 4.x (gratis, blender.org).
- ffmpeg en el PATH.
- La voz de Jose grabada (ElevenLabs) en MP3/WAV por cada video.
- Una foto de Jose la primera vez, para construir su personaje humano
  parecido a él; se guarda y se reutiliza en todos los videos.

## Instalación (una sola vez)

Pega este prompt en Claude Code:

```text
Instala esta skill en mi Claude Code: clona https://github.com/albercito/camiloclip-blender-3d y copia la carpeta en ~/.claude/skills/camiloclip-blender-3d (en Windows: %USERPROFILE%\.claude\skills\camiloclip-blender-3d). Verifica que Blender y ffmpeg estén instalados y dime solo «listo» o qué falta.
```

## Uso diario

1. Pega el guion (o la idea) y adjunta el audio de tu voz. La primera
   vez adjunta también una foto tuya para que tu personaje se parezca
   a ti.
2. Prompt corto:

```text
Usa la skill camiloclip-blender-3d con este guion y mi voz adjunta. Haz primero la prueba de 10 segundos y dime cuánto tardará el video completo.
```

3. Revisa la prueba. Si te gusta, dile «dale, renderiza todo».

El render es cuadro por cuadro y tarda: por eso siempre va primero la
prueba de 10 segundos y el aviso de tiempo estimado.
