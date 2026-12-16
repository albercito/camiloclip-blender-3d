---
name: camiloclip-blender-3d
description: Crea videos verticales 9:16 de CamiloClip en Blender (Windows) estilo mundo-diorama 3D de ALTA DENSIDAD visual - escenarios miniatura completos y poblados a hora dorada, textura procedural en cada superficie, detalle secundario en cada asset, cientos de instancias (bosque, multitud, props), Jose humano detallado parecido a él dentro de la escena, cámara en vuelo continuo, cifras y datos como objetos del mundo. Úsala cuando Jose pida un video CamiloClip animado en Blender a partir de un guion o idea y su voz grabada de ElevenLabs, con escenas sincronizadas segundo a segundo con la narración, subtítulos en mayúsculas con palabra clave amarilla, sonido a tiempo, voto A/B y tarjeta final CamiloClip.
---

# CamiloClip Blender 3D — mundos diorama de alta densidad

Skill para Claude Code en Windows. Jose pega prompts cortos; tú haces
todo el trabajo técnico y le hablas en español simple, sin jerga. Nunca
le pidas que aprenda Blender ni que ajuste cosas a mano.

## La regla que manda: NADA de low-poly pelado

Jose ya rechazó una versión por verse «muy low poly, con pocos
polígonos». El estilo de referencia se ve rico NO por una caja bonita,
sino por la suma de cinco cosas, y las cinco son obligatorias:

1. **Textura en cada superficie grande.** Suelos de adoquín/césped/
   asfalto con textura procedural y bump, fachadas de ladrillo, tejas,
   corteza, tela. Un suelo o pared de color plano = video pobre.
2. **Detalle secundario en cada asset.** Edificio = fachada + cornisa
   + frontón + ventanas con marco/cristal/travesaños + puerta + toldo
   + chimenea. Carro = carrocería redondeada + cristal + ruedas con
   rin + faros + espejos + placa. Letrero = marco + panel + patas +
   focos. Si un objeto se puede describir con una sola primitiva,
   está incompleto.
3. **Densidad e instancias.** Cientos de elementos por mundo: bosque
   de 200+ árboles en capas, multitud de 300+, hierba/flores/rocas/
   arbustos repartidos, farolas, bancos, barriles, cajas, banderines,
   guirnaldas. El cuadro nunca tiene huecos vacíos.
4. **Geometría suave.** Bevel de 3–4 segmentos en todo lo de
   arquitectura, subdivisión en lo orgánico y en Jose, esferas/conos
   de 24–40 segmentos, siluetas irregulares con desplazamiento de
   ruido en copas/rocas/nieve. Nada de facetas visibles ni bordes de
   caja afilados llegando a cámara.
5. **Luz y postproceso de cine.** Sol bajo de hora dorada con sombras
   largas suaves, relleno de cielo, rebote cálido, niebla pastel de
   distancia, bloom en farolas/bombillas, profundidad de campo suave,
   motion blur en los vuelos y whip pans, AgX con contraste.

Los scripts ya traen todo esto hecho (`material_pbr`,
`material_ladrillo`, `detalle_geometria`, `edificio`, `bosque`,
`poblar_mundo`, `jose` detallado…). Úsalos; no vuelvas a primitivas
peladas «para ir rápido».

## Qué produces

Un MP4 vertical 1080×1920, 30 fps, de 60–90 segundos:

- **Mundos-diorama 3D detallados**, construidos por código: escenarios
  miniatura completos y poblados (pueblo, carretera, puerto, montaña,
  barrio, estadio, hangares…), materiales PBR con variación
  procedural, sombreado suave. Sin contorno negro, sin toon, sin
  fotorrealismo de personas.
- **Hora dorada casi permanente:** cielo degradado rosa/naranja/azul
  pastel CON nubes procedurales, sol bajo, sombras largas suaves
  azuladas, niebla pastel. La luz puede evolucionar: día → atardecer
  → noche con farolas y guirnaldas encendidas (emisivos + bloom).
- **Cámara en vuelo continuo:** nunca quieta. Travellings bajos,
  órbitas, subidas a cenital y bajadas a calle, whip pans con motion
  blur entre mundos, DOF suave al pasar cerca de props.
- **El dato es un objeto del mundo:** si la voz dice una cifra, la
  cifra está en una valla con marco y focos, un letrero de marquesina
  con bombillas, una pantalla o la forma la multitud en el suelo.
  Lo que la voz dice, se ve ese mismo segundo.
- Jose humano detallado parecido a él dentro del mundo, subtítulos en
  mayúsculas con la palabra clave en amarillo, música y efectos a
  tiempo, cierre con voto A/B hablado y tarjeta final «CamiloClip»
  (con la o).

## Personajes (originales, siempre los mismos)

Guarda los personajes como assets reutilizables (`personajes.blend`) y
enlázalos en cada video. Nunca los rediseñes entre escenas ni videos.
Nunca copies personajes de otro creador: los de Jose son suyos.

- **Jose (protagonista):** humano parecido a Jose con el nivel de
  detalle de `scripts/personaje_jose.py`: ojos con blanco/iris/
  pupila/brillo, cejas, nariz con fosas, labios y dientes, pelo en
  mechones, gorra roja con paneles/costuras/botón/visera curva y P
  blanca en relieve, camiseta con cuello y mangas, brazos con codo,
  manos con dedos, reloj negro completo (correa, caja, pantalla,
  corona), cadena de eslabones de oro metálico con cruz, pantalón
  con bolsillos, zapatos con suela y cordones. Piel con SSS, tela con
  ruido procedural. Rasgos basados en su foto (cara, tono de piel,
  pelo, cejas, nariz, sonrisa): Jose puede adjuntarla la primera vez;
  construyes el personaje UNA vez, lo guardas y lo reutilizas. Si no
  adjunta foto, pídesela en una línea y usa mientras tanto un joven
  dominicano genérico con esos rasgos fijos. Nada de criaturas ni
  mascotas como protagonista: es Jose humano.
  - Dos tamaños del mismo asset: **Jose en el mundo** (pequeño,
    caminando/conduciendo/señalando dentro del diorama) y **Jose
    héroe** (grande, gancho si hace falta y cierre con voto A/B y
    tarjeta final).
  - Su gorra roja es el punto de color que lo hace reconocible en
    cualquier escenario, aunque esté lejos.
- **Multitud:** figuritas con pelo o gorra, brazos, piernas y
  zapatos, ropa y tonos de piel variados (`figurita()` ya lo hace).
  Cientos de copias para llenar plazas, filas y formar cifras o
  palabras en el suelo vistas desde cenital (2–3 personas por punto
  para que el trazo se vea sólido).
- **Secundarios con nombre:** un rasgo grande y legible por personaje
  (sombrero, pelo, bigote, lentes, uniforme) con el mismo nivel de
  detalle de cara y ropa que Jose si van cerca de cámara; silueta
  clara a distancia. Expresiones por sustitución en planos cercanos.

## Estilo visual obligatorio (mínimos, no sugerencias)

- **Materiales:** todo con `material_pbr` o texturas procedurales
  (`material_ladrillo`, `material_suelo`, `material_cristal`,
  `material_emisivo`). Rugosidad variada por material (pintura de
  carro 0.28 con metalicidad leve, cristal 0.08, oro metálico 1.0,
  tela 0.92, piel con SSS). Prohibido color plano sin variación en
  cualquier superficie que ocupe más del ~5% del cuadro.
- **Geometría:** bevel 3–4 segmentos en arquitectura y props,
  subdivisión 1–2 en orgánico/personajes/assets héroe, cilindros y
  esferas de 24–40 segmentos, desplazamiento de ruido en copas,
  rocas, nieve y terreno. Ninguna faceta visible a 1080×1920.
- **Densidad por mundo (cuéntala antes de renderizar):**
  - Fondo en capas: bosque/montañas/edificios lejanos instanciados
    (200+ árboles o equivalente) + niebla pastel que los funde.
  - Medio: 8–20 edificios/estructuras completas o el set principal
    con todo su detalle secundario.
  - Frente/props: 30+ objetos pequeños (farolas, bancos, barriles,
    cajas, arbustos, rocas, banderines, guirnaldas, vehículos).
  - Suelo vivo: textura + scatter de hierba/flores/piedras (300+).
  - Gente cuando la escena la pide: 300+ en multitud, nunca 40.
  - Si un plano se ve vacío en cualquier esquina, falta densidad:
    llama a `poblar_mundo()` y añade capas antes de seguir.
- **Luz:** sol bajo hora dorada (sombras largas suaves), relleno azul
  de cielo, rebote cálido, emisivos en farolas/bombillas/ventanas/
  faros con bloom del compositor, niebla volumétrica ligera.
- **Todo se mueve:** vehículos, ruedas, gente caminando, banderas,
  agua de fuente, luces, nubes. Nada congelado.
- **Cámara:** vuelo continuo con curvas suaves, DOF f/2.8 enfocado en
  el sujeto/dato, motion blur shutter 0.5. Nunca plano quieto >2 s.

## Lista de verificación de calidad (antes de entregar la prueba)

Si algo de esto falla, está mal y se corrige antes de enseñarle nada
a Jose. «Si se ve low poly, está mal»:

- [ ] ¿Algún suelo, pared o techo es de color plano sin textura?
- [ ] ¿Algún objeto es una primitiva pelada (caja/cono/esfera sin
      detalle secundario)?
- [ ] ¿Se ven facetas, bordes afilados de caja o siluetas perfectas
      de primitiva?
- [ ] ¿El fondo tiene capas (bosque/edificios lejanos + niebla) o se
      acaba el mundo en un borde vacío?
- [ ] ¿Hay 30+ props y scatter de suelo, o huecos vacíos en cuadro?
- [ ] ¿Jose tiene cara completa, gorra con P, reloj y cadena
      legibles en su tamaño de plano?
- [ ] ¿Farolas/bombillas/ventanas brillan con bloom y las sombras
      son largas y suaves?
- [ ] ¿La cámara vuela todo el tiempo, con motion blur y DOF suave?
- [ ] ¿El dato de la voz está como objeto del mundo en ese segundo?
- [ ] ¿Render a 1080×1920 con los samples de abajo, sin ruido?

## Flujo de trabajo

### 1. Entrada
Jose te da el guion (o solo la idea) y el audio de su voz
(ElevenLabs). La primera vez puede adjuntar su foto para construir su
personaje. Si falta el audio, pídelo en una línea y espera; no
inventes la voz. Si solo trae la idea, escribe tú el guion en su
formato (mínimo 1 minuto, directo al caso sin entrada larga) y
muéstraselo en pocas líneas antes de animar.

### 2. Plan segundo a segundo (antes de animar)
- Transcribe el audio con tiempos por palabra (Whisper local o el
  alineador que tengas) y genera `plan.json`: por frase, segundo de
  inicio/fin, mundo, acción visual, cámara, texto en el mundo, sonido.
- Regla de oro: **lo que la voz dice, pasa en pantalla ese mismo
  segundo, casi siempre literal.** Dice una cifra → cifra en valla o
  formada por la multitud. Dice «se llena» → se llena de gente.
  Dice «sube» → la cámara sube con el objeto.
- Gancho: movimiento y dato grande desde el segundo 0, sin intro ni
  logo. Primera cifra/revelación antes del segundo 4.
- Un mundo o zona nueva cada 3–6 segundos. Estructura: gancho con
  dato → problema en un mundo → exageración/escala → giro →
  explicación con gráfico o letrero animado → lección → una sola
  pregunta → voto A/B hablado con Jose héroe → línea corta «Búscalo
  en mi perfil» si el guion la trae → tarjeta CamiloClip (1,5–2 s).
- Muéstrale el plan en una tabla corta (segundo | qué se ve) y sigue
  sin esperar aprobación salvo que pida cambios.

### 3. Mundos y cámara
- Construye cada mundo por código con los generadores de
  `scripts/mundo_diorama.py` (`edificio`, `hangar`, `arbol`, `bosque`,
  `plaza`, `carretera`, `carro`, `letrero`, `letrero_bombillas`,
  `multitud`, `cifra_con_gente`, `poblar_mundo`…), que ya traen el
  detalle obligatorio. Reutiliza mundos guardados cambiando colores,
  letreros y hora del día, sin bajar la densidad.
- Cámara en vuelo continuo (bezier, ease in/out): travelling bajo
  siguiendo carretera/vía/río, órbita sobre la plaza, subida a
  cenital para revelar la cifra de gente, bajada a calle entre
  edificios, empuje hacia el letrero del dato. Transiciones: whip pan
  con motion blur o vuelo que atraviesa puerta/túnel/nube, cayendo en
  la palabra clave.

### 4. Animación
- Movimiento constante y legible sin sonido: vehículos, multitud
  caminando con balanceo, objetos que caen/giran/crecen, carteles que
  caen con rebote, contadores que suben, chorros de fuente, banderas.
- Escala exagerada para el dato: filas que no terminan, montañas de
  objetos, cifras gigantes formadas por gente.
- Jose en el mundo actúa la frase: camina, señala el letrero, conduce,
  se encoge de hombros, celebra. Gestos grandes aunque esté lejos.

### 5. Subtítulos
- Golpes de 1–4 palabras sincronizados con la voz (`scripts/
  subtitulos.py`), mayúsculas, letra gruesa, blancos con contorno
  oscuro en el tercio inferior, **palabra clave en amarillo**.
- Sin caja de fondo. Que no tapen el letrero del dato ni la tarjeta.

### 6. Sonido
- Voz al frente, inteligible, sin pausas muertas. Música libre de
  derechos constante bajo la voz con ducking (`scripts/
  mezcla_audio.py`), sube en la escena fuerte.
- Efectos en el momento exacto: motor/tren, multitud, cartel que cae,
  caja registradora, suspenso antes del giro, whoosh en cada whip pan.
- Mezcla final ≈ −14 LUFS integrados, pico ≤ −1 dBTP, volumen parejo.

### 7. Render (calidad primero, avisa el tiempo, prueba de 20 s)
- **Prueba de 20 segundos primero** (gancho + primer mundo + vuelo +
  dato), a 1080×1920 y calidad final, para que Jose juzgue detalle,
  sincronía y subtítulos. Pásale tú la lista de verificación antes de
  enseñársela. Solo con su OK renderizas el video completo.
- **Ajustes:** Eevee alta calidad (TAA 128 samples, sombras suaves,
  volumétricos) como ruta normal en Windows; Cycles (192 samples con
  denoiser, GPU si hay) para el render final si el tiempo lo permite
  y Jose lo aprueba. 1080×1920, 30 fps, motion blur y DOF siempre.
- **Avisa el tiempo con honestidad:** este nivel de detalle renderiza
  más lento que un low-poly pelado. Dile a Jose el estimado en una
  línea simple («con este detalle tarda como X») antes de empezar.
  Renderiza por mundos/bloques y une con ffmpeg; un fallo no pierde
  el video entero. Si hay que recortar, recorta samples o fondo
  lejano, nunca textura, detalle del dato ni a Jose.
- Entrega un solo MP4 final `camiloclip-<tema>.mp4` y dile dónde quedó.

## Scripts de apoyo

- `scripts/blender_scene.py` — escena 1080×1920, materiales PBR
  procedurales (`material_pbr`, `material_ladrillo`, `material_suelo`,
  `material_cristal`, `material_emisivo`), `detalle_geometria`
  (bevel/subdivisión/normales), `desplazar` (ruido), cielo hora
  dorada con nubes, niebla pastel, compositor con bloom, DOF, motion
  blur, Eevee alto o Cycles. `blender --background --python
  scripts/blender_scene.py`.
- `scripts/mundo_diorama.py` — generadores con detalle completo:
  edificios con fachada/cornisa/frontón/ventanas/puerta/toldo,
  hangares con costillas y marquesina, árboles ramificados con copa
  irregular, bosque denso instanciado, plaza con fuente, carretera
  con aceras, carros completos, vallas con focos, letreros de
  bombillas, farolas con luz real, guirnaldas, banderines, bancos,
  barriles, cajas, rocas, hierba/flores, multitud detallada, cifras
  con gente y `poblar_mundo()` para la densidad obligatoria.
- `scripts/personaje_jose.py` — Jose humano detallado parecido a él
  (cara completa, pelo en mechones, gorra con paneles y P en relieve,
  manos con dedos, reloj completo, cadena de eslabones con cruz,
  zapatos con cordones), versión mundo y héroe, listo para asset.
- `scripts/subtitulos.py` — subtítulos `.ass` en golpes de palabras
  con la palabra clave en amarillo, desde JSON de palabras con tiempos.
- `scripts/mezcla_audio.py` — mezcla voz + música con ducking +
  efectos con ffmpeg, normaliza a −14 LUFS.

Adapta los scripts a cada video; no los trates como intocables, pero
mantén el nivel de detalle, la densidad y los personajes fijos.

## Reglas que no se rompen

- Mundos, personajes y arte originales de CamiloClip. Nunca copies
  personajes, nombres, historias, textos ni el producto de otro
  creador, aunque Jose mande un reel de referencia: se recrea el
  estilo y el nivel de detalle, no el contenido.
- Si se ve low poly, está mal: no entregues la prueba hasta pasar la
  lista de verificación.
- Tarjeta final siempre «CamiloClip» con la o. El voto A/B se dice en
  voz alta y se ve en pantalla.
- Sin enlace ni precio de su producto en el video; solo «Búscalo en
  mi perfil» si el guion lo trae.
- No prometas que quedará idéntico a una referencia antes de la
  prueba de 20 segundos.
- Habla en español simple y corto. Jose pega prompts cortos: no le
  devuelvas listas técnicas largas.
