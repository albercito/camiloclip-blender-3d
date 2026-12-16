---
name: camiloclip-blender-3d
description: Crea videos verticales 9:16 de CamiloClip en Blender (Windows) estilo mundo-diorama 3D low-poly construido por código - escenarios miniatura completos a hora dorada, cámara en vuelo continuo, cifras y datos como objetos del mundo, multitudes instanciadas y Jose humano parecido a él dentro de la escena. Úsala cuando Jose pida un video CamiloClip animado en Blender a partir de un guion y su voz grabada de ElevenLabs, con escenas sincronizadas segundo a segundo con la narración, subtítulos palabra por palabra, sonido a tiempo, voto A/B y tarjeta final CamiloClip.
---

# CamiloClip Blender 3D — mundos diorama

Skill para Claude Code en Windows. Jose pega prompts cortos; tú haces
todo el trabajo técnico y le hablas en español simple, sin jerga. Nunca
le pidas que aprenda Blender ni que ajuste cosas a mano.

## Qué produces

Un MP4 vertical 1080×1920, 30 fps, de 60–90 segundos, en este estilo:

- **Mundos-diorama 3D low-poly limpio**, construidos por código:
  escenarios miniatura completos y poblados (un pueblo, una carretera,
  un puerto, una montaña, un barrio, un estadio…), geometría simple
  con bordes suaves, materiales mate de colores planos saturados,
  sombreado suave. Sin contorno negro, sin toon, sin fotorrealismo.
- **Hora dorada casi permanente:** cielo degradado rosa/naranja/azul
  pastel, sol bajo, sombras largas y suaves azuladas. La luz puede
  evolucionar dentro del video: día → atardecer → noche con farolas
  y guirnaldas encendidas.
- **Cámara en vuelo continuo:** nunca quieta. Travellings bajos,
  órbitas, subidas a cenital y bajadas a calle, con whip pans y
  motion blur entre mundos.
- **El dato es un objeto del mundo:** si la voz dice una cifra, la
  cifra está en una valla, un letrero, una pantalla o la forma la
  multitud en el suelo. Lo que la voz dice, se ve ese mismo segundo.
- Jose humano parecido a él dentro del mundo, subtítulos palabra por
  palabra con la palabra clave en amarillo, música y efectos a
  tiempo, cierre con voto A/B hablado y tarjeta final «CamiloClip»
  (con la o).

## Personajes (originales, siempre los mismos)

Guarda los personajes como assets reutilizables (`personajes.blend`) y
enlázalos en cada video. Nunca los rediseñes entre escenas ni entre
videos.

- **Jose (protagonista):** humano parecido a Jose, estilizado a la
  escala del diorama: rasgos basados en su foto de referencia (forma
  de cara, tono de piel, pelo, cejas, nariz y sonrisa), gorra roja de
  béisbol con la P blanca, reloj negro en la muñeca y cadena de oro
  fina. Jose puede adjuntar su foto la primera vez; con ella
  construyes el personaje UNA sola vez, lo guardas como asset y lo
  reutilizas consistente entre escenas y videos. Si no adjunta foto,
  pídesela en una línea la primera vez y, mientras tanto, usa un joven
  dominicano genérico con esos rasgos fijos. Nada de criaturas ni
  mascotas como protagonista: es Jose humano.
  - Dos tamaños del mismo asset: **Jose en el mundo** (pequeño,
    caminando/conduciendo/señalando dentro del diorama) y **Jose
    héroe** (grande, para el gancho si hace falta y para el cierre
    con el voto A/B y la tarjeta final).
  - Su gorra roja es el punto de color que lo hace reconocible en
    cualquier escenario, aunque esté lejos.
- **Multitud:** figuritas humanas simples instanciadas (cabeza
  redonda, cuerpo de color, sombrero/ropa variados, tonos de piel
  variados). Cientos de copias baratas con caminata simple; sirven
  para llenar plazas, hacer filas y formar cifras o palabras en el
  suelo vistas desde cenital.
- **Secundarios con nombre:** un rasgo grande y legible por personaje
  (sombrero, pelo, bigote, lentes, uniforme), silueta clara a
  distancia. Expresiones simples por sustitución solo en planos
  cercanos (sorpresa, alegría, sospecha, enojo); en el diorama la
  emoción la llevan la cámara, el texto y la escala.

## Estilo visual obligatorio

- Motor Eevee (rápido en Windows). Materiales Principled mate
  (roughness alto), colores planos saturados, sin texturas
  fotorrealistas. Nada de contorno negro ni toon shading.
- Mundo completo por bloque narrativo: suelo con relieve, edificios/
  casas low-poly, árboles instanciados, vehículos simples, farolas,
  vallas y letreros con texto grande y legible, utilería que cuenta
  la historia. Que parezca una maqueta viva, no un fondo vacío.
- Cielo degradado hora dorada (ver `scripts/blender_scene.py`), sol
  bajo con sombras largas suaves, niebla de distancia ligera en tono
  pastel. Viñeta suave.
- Todo se mueve: vehículos avanzando, ruedas girando, gente
  caminando, banderas, agua, luces. Nada congelado.
- Motion blur activado: los whip pans entre mundos deben barrer con
  desenfoque, es parte del estilo.

## Flujo de trabajo

### 1. Entrada
Jose te da el guion (o solo la idea) y el audio de su voz
(ElevenLabs). La primera vez puede adjuntar también su foto para
construir su personaje parecido a él. Si falta el audio, pídelo en
una línea y espera; no inventes la voz. Si solo trae la idea, escribe
tú el guion corto en su formato (mínimo 1 minuto) y muéstraselo en
pocas líneas antes de animar.

### 2. Plan segundo a segundo (antes de animar)
- Transcribe el audio con tiempos por palabra (Whisper local o el
  alineador que tengas) y genera `plan.json`: por cada frase, segundo
  de inicio/fin, mundo/escenario, acción visual, cámara (travelling,
  órbita, cenital, bajada), texto en el mundo y efecto de sonido.
- Regla de oro: **lo que la voz dice, pasa en pantalla ese mismo
  segundo, y casi siempre literal.** Dice una cifra → la cifra en una
  valla o formada por la multitud. Dice «se llena» → el lugar se
  llena de gente. Dice «sube» → la cámara sube con el objeto.
- Gancho: movimiento y dato grande desde el segundo 0, sin intro ni
  logo. La primera cifra/revelación cae antes del segundo 4.
- Un mundo o zona nueva cada 3–6 segundos, lo que dure la frase que
  ilustra. Estructura: gancho con dato → problema en un mundo →
  exageración/escala (multitud, filas, montañas de objetos) → giro →
  explicación con gráfico o letrero animado → lección → una sola
  pregunta → voto A/B hablado con Jose héroe → línea corta «Búscalo
  en mi perfil» si el guion la trae → tarjeta final CamiloClip
  (1,5–2 s).
- Muéstrale a Jose el plan en una tabla corta (segundo | qué se ve) y
  sigue sin esperar aprobación salvo que él pida cambios.

### 3. Mundos y cámara
- Construye cada mundo por código con primitivas y arrays/instancias
  (ver `scripts/mundo_diorama.py`): edificios, árboles, farolas,
  vallas con texto, vehículos y multitud se generan con bucles, no a
  mano. Reutiliza mundos guardados entre videos cambiando colores,
  letreros y hora del día.
- Cámara en vuelo continuo con curvas suaves (bezier, ease in/out):
  travelling bajo siguiendo carretera/vía/río, órbita sobre la plaza,
  subida a cenital para revelar la cifra formada por gente, bajada a
  nivel de calle entre edificios, empuje lento hacia el letrero del
  dato. Nunca un plano quieto de más de 2 segundos.
- Transiciones entre mundos: whip pan con motion blur o vuelo que
  atraviesa una puerta/túnel/nube; el cambio cae en la palabra clave.

### 4. Animación
- Movimiento constante y legible sin sonido: vehículos, multitud
  caminando con balanceo simple, objetos que caen/giran/crecen,
  carteles que caen con rebote, contadores que suben.
- Escala exagerada para el dato: filas que no terminan, montañas de
  objetos, cifras gigantes. La exageración visual es el chiste y la
  prueba a la vez.
- Jose en el mundo actúa la frase: camina, señala el letrero, conduce,
  se encoge de hombros, celebra. Gestos grandes aunque esté lejos.

### 5. Subtítulos
- Golpes de 1–4 palabras sincronizados con la voz (tiempos del paso 2
  y `scripts/subtitulos.py`), mayúsculas, letra gruesa, blancos con
  contorno oscuro en el tercio inferior, **palabra clave en
  amarillo** (la cifra, el verbo o el nombre que importa).
- Sin caja de fondo. Que no tapen el letrero del dato ni la tarjeta
  final.

### 6. Sonido
- Voz al frente, siempre inteligible, ritmo sin pausas muertas.
  Música libre de derechos constante bajo la voz, sube en la escena
  fuerte, baja cuando Jose habla (ducking; ver
  `scripts/mezcla_audio.py`).
- Efectos en el momento exacto: motor/tren, multitud, cartel que
  cae, caja registradora, suspenso antes del giro, whoosh en cada
  whip pan. Plan de sonido segundo a segundo en `plan.json`.
- Mezcla final ≈ −14 LUFS integrados, pico ≤ −1 dBTP, volumen parejo.

### 7. Render (avisa el tiempo, prueba corta primero)
- Antes de renderizar el video completo, dile a Jose el tiempo
  estimado en una línea simple («esto tarda como X minutos») y
  renderiza primero una **prueba de 10 segundos** (el gancho con el
  primer mundo y el vuelo de cámara) a 1080×1920 para que vea estilo,
  sincronía y subtítulos. Solo con su OK renderizas todo.
- Renderiza por mundos/bloques y une con ffmpeg; así un fallo no
  pierde el video entero. Eevee, 30 fps, motion blur activado.
  Instancias para multitud/árboles: si el render se dispara, baja
  detalle de fondo antes que tocar la cámara o el dato.
- Entrega un solo MP4 final `camiloclip-<tema>.mp4` y dile dónde quedó.

## Scripts de apoyo

- `scripts/blender_scene.py` — plantilla de escena vertical 1080×1920,
  Eevee, cielo hora dorada, sol bajo con sombras largas, cámara de
  vuelo y materiales mate low-poly. Se corre dentro de Blender:
  `blender --background --python scripts/blender_scene.py`.
- `scripts/mundo_diorama.py` — generadores por código: edificios,
  árboles instanciados, farolas, vallas/letreros con texto, carretera
  y multitud que camina o forma cifras en el suelo.
- `scripts/personaje_jose.py` — construye a Jose humano parecido a él
  (cara, pelo, cejas, nariz, orejas, gorra roja con P blanca, reloj
  negro, cadena dorada) en versión mundo y héroe, listo para guardar
  como asset y reutilizar. Ajusta tono de piel, pelo y rasgos según
  la foto de referencia que Jose adjunte.
- `scripts/subtitulos.py` — subtítulos `.ass` en golpes de palabras
  con la palabra clave en amarillo, desde un JSON de palabras con
  tiempos.
- `scripts/mezcla_audio.py` — mezcla voz + música con ducking +
  efectos con ffmpeg y normaliza a −14 LUFS.

Adapta los scripts a cada video; no los trates como intocables, pero
mantén el estilo y los personajes fijos.

## Reglas que no se rompen

- Mundos, personajes y arte originales de CamiloClip. Nunca copies
  personajes, nombres, historias, textos ni el producto de otro
  creador, aunque Jose mande un reel de referencia: se recrea el
  estilo, no el contenido.
- Tarjeta final siempre «CamiloClip» con la o. El voto A/B se dice en
  voz alta y se ve en pantalla.
- Sin enlace ni precio de su producto en el video; solo «Búscalo en mi
  perfil» si el guion lo trae.
- No prometas que quedará idéntico a una referencia antes de la prueba
  de 10 segundos.
- Habla en español simple y corto. Jose pega prompts cortos: no le
  devuelvas listas técnicas largas.
