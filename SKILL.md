---
name: camiloclip-blender-3d
description: Crea videos verticales 9:16 de CamiloClip en Blender (Windows) estilo caricatura 3D con contorno negro, colores planos saturados y personajes originales consistentes. Úsala cuando Jose pida un video CamiloClip animado en Blender a partir de un guion y su voz grabada de ElevenLabs, con escenas sincronizadas segundo a segundo con la narración, subtítulos palabra por palabra, sonido a tiempo, voto A/B y tarjeta final CamiloClip.
---

# CamiloClip Blender 3D

Skill para Claude Code en Windows. Jose pega prompts cortos; tú haces
todo el trabajo técnico y le hablas en español simple, sin jerga. Nunca
le pidas que aprenda Blender ni que ajuste cosas a mano.

## Qué produces

Un MP4 vertical 1080×1920, 30 fps, de 60–90 segundos: caricatura 3D con
contorno negro grueso, colores planos muy saturados, sombreado toon de
2–3 tonos, personajes originales de CamiloClip, cada acción ocurriendo
en el segundo exacto en que la narración la dice, subtítulos palabra por
palabra, música y efectos a tiempo, cierre con voto A/B hablado y
tarjeta final «CamiloClip» (con la o).

## Personajes (originales, siempre los mismos)

Guarda los personajes como assets reutilizables (`personajes.blend`) y
enlázalos en cada video. Nunca los rediseñes entre escenas ni entre
videos: misma cara, mismo rasgo de identidad, solo cambia el vestuario
si el guion lo pide.

- **Jose (protagonista/narrador visual):** humano en caricatura 3D toon
  con contorno negro, parecido a Jose: rasgos faciales basados en su
  foto de referencia (forma de cara, tono de piel, pelo, cejas, nariz y
  sonrisa), gorra roja de béisbol con la P blanca, reloj negro en la
  muñeca y cadena de oro fina. Jose puede adjuntar su foto la primera
  vez; con ella construyes el personaje UNA sola vez, lo guardas como
  asset y lo reutilizas consistente entre escenas y entre videos, sin
  rediseñarlo. Si no adjunta foto, pídesela en una línea la primera vez
  y, mientras tanto, usa un joven dominicano genérico con esos rasgos
  fijos. Nada de criaturas ni mascotas como protagonista: es Jose humano.
- **Babe (secundario opcional):** la criatura con gorra roja, reloj
  negro y cadena dorada puede aparecer solo como personaje secundario
  o cameo si el guion lo pide; nunca sustituye a Jose.
- **Secundarios:** un rasgo grande y legible por personaje (sombrero,
  pelo, bigote, lentes, uniforme). Silueta inconfundible a distancia.
- Proporciones propias: cabeza grande (≈40 % del cuerpo), cuerpo
  redondeado con cuello corto, brazos y piernas gruesos con manos y
  zapatos. Tonos de piel variados. Nada de caras blancas ni extremidades
  de palo: ese es el estilo de otro creador y no se copia.
- Expresiones por sustitución (shape keys o piezas intercambiables):
  sospecha (ojos entrecerrados), sorpresa (ojos círculo, boca en O),
  alegría/avaricia (sonrisa grande de dientes), satisfacción (ojos en
  arco), enojo (cejas caídas), tristeza, miedo. Cambia la expresión en
  la palabra exacta que la provoca.

## Estilo visual obligatorio

- Motor Eevee (rápido en Windows). Materiales toon: color plano +
  1–2 tonos de sombra. Contorno negro grueso en personajes y objetos
  clave (método inverted hull o Line Art; ver `scripts/blender_scene.py`).
- Paleta por escena: 2–3 colores dominantes por locación; Jose conserva
  el rojo de su gorra para reconocerse en cualquier fondo. Viñeta suave en bordes.
- Fondos simples pero con utilería que cuenta la historia: letreros,
  pantallas, relojes, placas con texto legible y grande.
- Luz natural suave, sombras azuladas ligeras. Nada de low-poly, puffy
  ni claymation; nada fotorrealista.
- Profundidad de campo leve solo en tomas sobre el hombro.

## Flujo de trabajo

### 1. Entrada
Jose te da el guion y el audio de su voz (ElevenLabs). La primera vez
puede adjuntar también su foto para construir su personaje parecido a él. Si falta el
audio, pídelo en una línea y espera; no inventes la voz. Si falta el
guion, pídelo igual.

### 2. Plan segundo a segundo (antes de animar)
- Transcribe el audio con tiempos por palabra (Whisper local o el
  alineador que tengas) y genera `plan.json`: por cada frase, segundo de
  inicio/fin, acción visual, personaje, expresión, cámara y efecto de
  sonido.
- Regla de oro: **lo que la voz dice, pasa en pantalla ese mismo
  segundo.** Si dice «se encoge de hombros», se encoge; si dice un
  número, el número aparece o crece en pantalla.
- Gancho: acción visible desde el segundo 0, sin intro ni logo. La
  primera sorpresa/reacción grande cae antes del segundo 4.
- Estructura: gancho con conflicto → decisión → exageración/fantasía →
  tensión → giro → explicación (gráfico animado si hay datos) → lección
  → una sola pregunta → voto A/B hablado → línea corta «Búscalo en mi
  perfil» si el guion la trae → tarjeta final CamiloClip (1,5–2 s).
- Muéstrale a Jose el plan en una tabla corta (segundo | qué se ve) y
  sigue sin esperar aprobación salvo que él pida cambios.

### 3. Escenas y cámara
- Una locación por bloque narrativo; reutiliza sets guardados.
- Cámara casi nunca quieta: empuje lento, seguimiento suave o zoom
  rápido a la cara en la sorpresa (la cara llena el ancho del cuadro).
- Alterna: plano general de locación, plano medio, primerísimo plano de
  reacción, sobre-el-hombro con primer plano desenfocado, cenital de
  objetos para explicar.
- Cortes duros en los cambios de idea; el corte cae en la palabra clave.

### 4. Animación
- Movimientos exagerados y elásticos (squash & stretch), anticipación
  breve (3–5 frames) y remate rápido en la palabra clave.
- Gestos grandes: brazos en alto, saltos, caídas, encogerse, señalar el
  dato. Que se entienda sin sonido.
- Parpadeo y respiración sutiles siempre; nadie queda congelado.
- Gráficos de datos: barras/columnas que crecen hasta exagerar, con el
  número grande en pantalla.

### 5. Subtítulos
- Palabra por palabra o en golpes de 1–4 palabras, sincronizados con la
  voz (usa los tiempos del paso 2 y `scripts/subtitulos.py`).
- Blancos, letra gruesa redondeada, contorno negro, centrados en el
  tercio inferior, sin caja de fondo. Que no tapen la acción ni la
  tarjeta final.

### 6. Sonido
- Voz al frente, siempre inteligible. Música libre de derechos suave al
  inicio, sube en la escena fuerte, baja o calla cuando Jose habla
  (ducking automático; ver `scripts/mezcla_audio.py`).
- Efectos en el momento exacto: escaneo, puerta, reloj, golpe, moneda,
  suspenso antes del giro. Plan de sonido segundo a segundo en
  `plan.json`.
- Mezcla final ≈ −14 LUFS integrados, pico ≤ −1 dBTP.

### 7. Render (avisa el tiempo, prueba corta primero)
- Antes de renderizar el video completo, dile a Jose el tiempo estimado
  en una línea simple («esto tarda como X minutos») y renderiza primero
  una **prueba de 10 segundos** (el gancho) a 1080×1920 para que vea
  estilo, sincronía y subtítulos. Solo con su OK renderizas todo.
- Renderiza por escenas a PNG/EXR o MP4 por bloque y une con ffmpeg;
  así un fallo no pierde el video entero. Eevee, 30 fps, motion blur
  suave opcional si no dispara el tiempo.
- Entrega un solo MP4 final `camiloclip-<tema>.mp4` y dile dónde quedó.

## Scripts de apoyo

- `scripts/blender_scene.py` — plantilla de escena vertical 1080×1920,
  Eevee, cámara, luz, materiales toon y contorno. Se corre dentro de
  Blender: `blender --background --python scripts/blender_scene.py`.
- `scripts/personaje_jose.py` — construye a Jose humano con sus rasgos
  fijos (cara, pelo, cejas, nariz, orejas, gorra roja con P blanca,
  reloj negro, cadena dorada) y expresiones base, listo para guardar
  como asset y reutilizar. Ajusta tono de piel, pelo y rasgos según la
  foto de referencia que Jose adjunte.
- `scripts/subtitulos.py` — genera subtítulos `.ass` palabra por palabra
  desde un JSON de palabras con tiempos.
- `scripts/mezcla_audio.py` — mezcla voz + música con ducking + efectos
  con ffmpeg y normaliza a −14 LUFS.

Adapta los scripts a cada video; no los trates como intocables, pero
mantén el estilo y los personajes fijos.

## Reglas que no se rompen

- Personajes y arte originales de CamiloClip. Nunca copies personajes,
  nombres, historias ni textos de otro creador, aunque Jose mande un
  reel de referencia: se recrea el estilo, no el contenido.
- Tarjeta final siempre «CamiloClip» con la o. El voto A/B se dice en
  voz alta y se ve en pantalla.
- Sin enlace ni precio de su producto en el video; solo «Búscalo en mi
  perfil» si el guion lo trae.
- No prometas que quedará idéntico a una referencia antes de la prueba
  de 10 segundos.
- Habla en español simple y corto. Jose pega prompts cortos: no le
  devuelvas listas técnicas largas.
